from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from django.views.decorators.http import require_http_methods
from django.utils import timezone
from datetime import timedelta
import qrcode
import io
from django.core.files.base import ContentFile

from core.models import (
    Student, ClearanceRequest, Department, BlockchainRecord,
    ClearanceCertificate, Notification, ActivityLog
)
from core.forms import StudentRegistrationForm, ClearanceRequestForm, ClearanceApprovalForm, LoginForm
from blockchain.web3_utils import BlockchainManager


def log_activity(user, action, description="", ip_address=None):
    """Helper function to log activities"""
    ActivityLog.objects.create(
        user=user,
        action=action,
        description=description,
        ip_address=ip_address
    )


def get_client_ip(request):
    """Get client IP address from request"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


def get_user_role(user):
    """Determine the role of a user: student, department, or admin"""
    if hasattr(user, 'student'):
        return 'student'
    if hasattr(user, 'managed_department'):
        return 'department'
    return 'admin'


# Authentication Views
def register(request):
    """Student registration view"""
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            log_activity(user, 'LOGIN', 'Student registered', get_client_ip(request))
            login(request, user)
            messages.success(request, 'Registration successful! Welcome to the clearance system.')
            return redirect('student_dashboard')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = StudentRegistrationForm()

    return render(request, 'auth/register.html', {'form': form})


def login_view(request):
    """User login view"""
    if request.user.is_authenticated:
        role = get_user_role(request.user)
        if role == 'student':
            return redirect('student_dashboard')
        elif role == 'department':
            return redirect('department_dashboard')
        else:
            return redirect('admin_dashboard')

    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            try:
                user = User.objects.get(email=email)
                user = authenticate(request, username=user.username, password=password)

                if user is not None:
                    login(request, user)
                    log_activity(user, 'LOGIN', 'User logged in', get_client_ip(request))
                    messages.success(request, 'Login successful!')

                    role = get_user_role(user)
                    if role == 'student':
                        return redirect('student_dashboard')
                    elif role == 'department':
                        return redirect('department_dashboard')
                    else:
                        return redirect('admin_dashboard')
                else:
                    messages.error(request, 'Invalid email or password.')
            except User.DoesNotExist:
                messages.error(request, 'User not found.')
    else:
        form = LoginForm()

    return render(request, 'auth/login.html', {'form': form})


@login_required(login_url='login')
def logout_view(request):
    """User logout view"""
    log_activity(request.user, 'LOGOUT', 'User logged out', get_client_ip(request))
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')


# Student Views
@login_required(login_url='login')
def student_dashboard(request):
    """Student dashboard view"""
    try:
        student = Student.objects.get(user=request.user)
    except Student.DoesNotExist:
        messages.error(request, 'Student profile not found.')
        return redirect('login')

    clearances = ClearanceRequest.objects.filter(student=student)
    notifications = Notification.objects.filter(user=request.user).order_by('-created_at')[:5]

    total_departments = Department.objects.count()
    approved_count = clearances.filter(status='APPROVED').count()
    pending_count = clearances.filter(status='PENDING').count()
    rejected_count = clearances.filter(status='REJECTED').count()

    progress = int((approved_count / total_departments * 100)) if total_departments > 0 else 0

    context = {
        'student': student,
        'clearances': clearances,
        'notifications': notifications,
        'progress': progress,
        'approved_count': approved_count,
        'pending_count': pending_count,
        'rejected_count': rejected_count,
        'total_departments': total_departments,
    }

    return render(request, 'student/dashboard.html', context)


@login_required(login_url='login')
def start_clearance(request):
    """Start clearance process for student"""
    try:
        student = Student.objects.get(user=request.user)
    except Student.DoesNotExist:
        messages.error(request, 'Student profile not found.')
        return redirect('login')

    departments = Department.objects.all()

    for department in departments:
        ClearanceRequest.objects.get_or_create(
            student=student,
            department=department
        )

    log_activity(request.user, 'REQUEST_CREATED', 'Started clearance process', get_client_ip(request))
    messages.success(request, 'Clearance process started! All departments are awaiting your request.')

    return redirect('student_dashboard')


@login_required(login_url='login')
def clearance_details(request):
    """View detailed clearance status"""
    try:
        student = Student.objects.get(user=request.user)
    except Student.DoesNotExist:
        messages.error(request, 'Student profile not found.')
        return redirect('login')

    clearances = ClearanceRequest.objects.filter(student=student).select_related('department')

    context = {
        'student': student,
        'clearances': clearances,
    }

    return render(request, 'student/clearance_details.html', context)


@login_required(login_url='login')
def view_notifications(request):
    """View all notifications"""
    notifications = Notification.objects.filter(user=request.user).order_by('-created_at')

    unread = notifications.filter(is_read=False)
    for notif in unread:
        notif.is_read = True
        notif.read_at = timezone.now()
        notif.save()

    context = {
        'notifications': notifications,
    }

    return render(request, 'notifications.html', context)


@login_required(login_url='login')
def download_certificate(request):
    """Download clearance certificate"""
    try:
        student = Student.objects.get(user=request.user)
        certificate = ClearanceCertificate.objects.get(student=student)

        if certificate.certificate_file:
            response = HttpResponse(certificate.certificate_file, content_type='application/pdf')
            response['Content-Disposition'] = f'attachment; filename="clearance_certificate_{student.student_id}.pdf"'
            return response
        else:
            messages.error(request, 'Certificate not available yet.')
            return redirect('student_dashboard')
    except (Student.DoesNotExist, ClearanceCertificate.DoesNotExist):
        messages.error(request, 'No certificate found.')
        return redirect('student_dashboard')


# Department Officer Views
@login_required(login_url='login')
def department_dashboard(request):
    """Department officer dashboard"""
    try:
        department = Department.objects.get(officer_user=request.user)
    except Department.DoesNotExist:
        messages.error(request, 'No department is linked to your account. Ask an admin to assign you.')
        return redirect('login')

    pending_requests = ClearanceRequest.objects.filter(
        department=department,
        status='PENDING'
    ).select_related('student', 'student__user')

    approved_requests = ClearanceRequest.objects.filter(
        department=department,
        status='APPROVED'
    ).select_related('student', 'student__user')

    rejected_requests = ClearanceRequest.objects.filter(
        department=department,
        status='REJECTED'
    ).select_related('student', 'student__user')

    context = {
        'department': department,
        'pending_requests': pending_requests,
        'approved_requests': approved_requests,
        'rejected_requests': rejected_requests,
        'pending_count': pending_requests.count(),
        'approved_count': approved_requests.count(),
        'rejected_count': rejected_requests.count(),
    }

    return render(request, 'department/dashboard.html', context)


@login_required(login_url='login')
@require_http_methods(["GET", "POST"])
def approve_clearance(request, clearance_id):
    """Approve or reject a student clearance request"""
    clearance = get_object_or_404(ClearanceRequest, id=clearance_id)

    try:
        department = Department.objects.get(officer_user=request.user)
    except Department.DoesNotExist:
        messages.error(request, 'You are not authorised to review this request.')
        return redirect('login')

    if clearance.department != department:
        messages.error(request, 'You can only review requests for your own department.')
        return redirect('department_dashboard')

    if request.method == 'POST':
        form = ClearanceApprovalForm(request.POST, instance=clearance)
        if form.is_valid():
            updated_clearance = form.save(commit=False)
            updated_clearance.approved_by = request.user
            updated_clearance.approved_at = timezone.now()
            updated_clearance.save()

            # Record on blockchain (real or simulated)
            blockchain_manager = BlockchainManager()
            tx_hash, block_number, gas_used = blockchain_manager.record_clearance(
                student_id=updated_clearance.student.student_id,
                department=updated_clearance.department.department_name,
                status=updated_clearance.status
            )

            # Always save the blockchain record (tx_hash is never None now)
            BlockchainRecord.objects.update_or_create(
                clearance=updated_clearance,
                defaults={
                    'transaction_hash': tx_hash,
                    'block_number': block_number or 0,
                    'gas_used': gas_used,
                    'transaction_type': 'APPROVAL' if updated_clearance.status == 'APPROVED' else 'REJECTION',
                    'contract_address': blockchain_manager.contract_address or '',
                }
            )
            updated_clearance.blockchain_hash = tx_hash
            updated_clearance.blockchain_block_number = block_number
            updated_clearance.save()

            # Send notification to student
            Notification.objects.create(
                user=updated_clearance.student.user,
                title=f'{updated_clearance.department.department_name} Decision',
                message=f'Your clearance from {updated_clearance.department.department_name} has been {updated_clearance.status.lower()}.',
                notification_type='APPROVAL' if updated_clearance.status == 'APPROVED' else 'REJECTION',
                related_clearance=updated_clearance
            )

            action = 'REQUEST_APPROVED' if updated_clearance.status == 'APPROVED' else 'REQUEST_REJECTED'
            log_activity(request.user, action, f'Reviewed clearance for {updated_clearance.student.student_id}', get_client_ip(request))
            messages.success(request, f'Clearance {updated_clearance.status.lower()} successfully.')
            return redirect('department_dashboard')
    else:
        form = ClearanceApprovalForm(instance=clearance)

    context = {
        'clearance': clearance,
        'form': form,
    }

    return render(request, 'department/approve_clearance.html', context)


# Admin Views
@login_required(login_url='login')
def admin_dashboard(request):
    """Admin dashboard"""
    if not request.user.is_staff:
        messages.error(request, 'Access denied. You need an admin account.')
        return redirect('login')

    total_students = Student.objects.count()
    total_departments = Department.objects.count()
    total_clearances = ClearanceRequest.objects.count()
    approved_clearances = ClearanceRequest.objects.filter(status='APPROVED').count()
    blockchain_records = BlockchainRecord.objects.count()

    recent_activities = ActivityLog.objects.all().order_by('-timestamp')[:10]

    context = {
        'total_students': total_students,
        'total_departments': total_departments,
        'total_clearances': total_clearances,
        'approved_clearances': approved_clearances,
        'blockchain_records': blockchain_records,
        'recent_activities': recent_activities,
    }

    return render(request, 'admin/dashboard.html', context)


@login_required(login_url='login')
def blockchain_logs(request):
    """View blockchain transaction logs"""
    if not request.user.is_staff:
        messages.error(request, 'Access denied. You need an admin account.')
        return redirect('login')

    records = BlockchainRecord.objects.all().select_related(
        'clearance', 'clearance__student', 'clearance__department'
    ).order_by('-timestamp')

    # Check live blockchain connection status
    bm = BlockchainManager()
    blockchain_connected = bm.is_connected()

    context = {
        'records': records,
        'blockchain_connected': blockchain_connected,
        'total_records': records.count(),
    }

    return render(request, 'admin/blockchain_logs.html', context)


@login_required(login_url='login')
def blockchain_detail(request, tx_hash):
    """View details of a single blockchain record"""
    if not request.user.is_staff:
        messages.error(request, 'Access denied. You need an admin account.')
        return redirect('login')

    record = get_object_or_404(BlockchainRecord, transaction_hash=tx_hash)

    # Try to fetch live on-chain details
    bm = BlockchainManager()
    live_details = None
    if bm.is_connected() and not tx_hash.startswith('0xSIM'):
        live_details = bm.get_transaction_details(tx_hash)

    context = {
        'record': record,
        'live_details': live_details,
        'is_simulated': tx_hash.startswith('0xSIM'),
    }

    return render(request, 'admin/blockchain_detail.html', context)


# API Views
@login_required(login_url='login')
@require_http_methods(["GET"])
def get_notifications(request):
    """API endpoint to get notifications"""
    notifications = Notification.objects.filter(
        user=request.user,
        is_read=False
    ).values('id', 'title', 'message', 'notification_type', 'created_at')

    return JsonResponse({
        'notifications': list(notifications),
        'count': len(notifications)
    })


def home(request):
    """Home page"""
    if request.user.is_authenticated:
        role = get_user_role(request.user)
        if role == 'student':
            return redirect('student_dashboard')
        elif role == 'department':
            return redirect('department_dashboard')
        else:
            return redirect('admin_dashboard')

    return redirect('login')
