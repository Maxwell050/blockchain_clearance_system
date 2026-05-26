from django.db import models
from django.contrib.auth.models import User
from django.core.validators import URLValidator
from django.utils import timezone

class Department(models.Model):
    """Model for university departments"""
    DEPARTMENT_CHOICES = [
        ('LIBRARY', 'Library'),
        ('FINANCE', 'Finance'),
        ('HOSTEL', 'Hostel'),
        ('ICT', 'ICT Department'),
        ('EXAMINATIONS', 'Examinations Office'),
        ('FACULTY', 'Faculty Office'),
        ('ALUMNI', 'Alumni Office'),
        ('SPORTS', 'Sports Department'),
    ]
    
    department_code = models.CharField(max_length=20, unique=True)
    department_name = models.CharField(max_length=100, choices=DEPARTMENT_CHOICES)
    officer_name = models.CharField(max_length=100)
    officer_email = models.EmailField()
    officer_phone = models.CharField(max_length=20, blank=True)
    description = models.TextField(blank=True)
    # FIX: Link department directly to a User so officer lookup is reliable
    officer_user = models.OneToOneField(
        User, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='managed_department'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Departments"
        ordering = ['department_name']

    def __str__(self):
        return self.department_name


class Student(models.Model):
    """Model for students"""
    PROGRAM_CHOICES = [
        ('BSC_CS', 'BSc. Computer Science'),
        ('BSC_IT', 'BSc. Information Technology'),
        ('BSC_ENG', 'BSc. Engineering'),
        ('BA_BUS', 'BA. Business Administration'),
        ('BSC_MATH', 'BSc. Mathematics'),
    ]
    
    LEVEL_CHOICES = [
        (100, 'First Year'),
        (200, 'Second Year'),
        (300, 'Third Year'),
        (400, 'Fourth Year'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    student_id = models.CharField(max_length=20, unique=True)
    phone_number = models.CharField(max_length=20)
    program = models.CharField(max_length=20, choices=PROGRAM_CHOICES)
    level = models.IntegerField(choices=LEVEL_CHOICES)
    registration_date = models.DateTimeField(auto_now_add=True)
    profile_picture = models.ImageField(upload_to='profile_pictures/', null=True, blank=True)
    
    class Meta:
        ordering = ['-registration_date']

    def __str__(self):
        return f"{self.user.get_full_name()} ({self.student_id})"


class ClearanceRequest(models.Model):
    """Model for student clearance requests"""
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='clearances')
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='clearances')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    remarks = models.TextField(blank=True, null=True)
    approved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    requested_at = models.DateTimeField(auto_now_add=True)
    approved_at = models.DateTimeField(null=True, blank=True)
    blockchain_hash = models.CharField(max_length=256, blank=True, null=True)
    blockchain_block_number = models.IntegerField(null=True, blank=True)

    class Meta:
        unique_together = ('student', 'department')
        ordering = ['-requested_at']

    def __str__(self):
        return f"{self.student} - {self.department.department_name} ({self.status})"


class BlockchainRecord(models.Model):
    """Model for blockchain transaction records"""
    TRANSACTION_TYPE_CHOICES = [
        ('APPROVAL', 'Clearance Approval'),
        ('REJECTION', 'Clearance Rejection'),
        ('VERIFICATION', 'Certificate Verification'),
    ]

    clearance = models.OneToOneField(ClearanceRequest, on_delete=models.CASCADE, related_name='blockchain_record')
    transaction_hash = models.CharField(max_length=256, unique=True)
    block_number = models.IntegerField()
    transaction_type = models.CharField(max_length=20, choices=TRANSACTION_TYPE_CHOICES)
    timestamp = models.DateTimeField(auto_now_add=True)
    gas_used = models.IntegerField(null=True, blank=True)
    contract_address = models.CharField(max_length=42, blank=True)

    class Meta:
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.transaction_hash[:16]}... ({self.transaction_type})"


class ClearanceCertificate(models.Model):
    """Model for generated clearance certificates"""
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name='certificate')
    certificate_number = models.CharField(max_length=50, unique=True)
    issued_date = models.DateTimeField(auto_now_add=True)
    valid_until = models.DateTimeField()
    qr_code = models.ImageField(upload_to='qr_codes/', null=True, blank=True)
    certificate_file = models.FileField(upload_to='certificates/', null=True, blank=True)
    blockchain_verification_hash = models.CharField(max_length=256, blank=True)
    is_verified = models.BooleanField(default=False)

    class Meta:
        ordering = ['-issued_date']

    def __str__(self):
        return f"Certificate {self.certificate_number} - {self.student}"


class Notification(models.Model):
    """Model for system notifications"""
    NOTIFICATION_TYPES = [
        ('APPROVAL', 'Department Approval'),
        ('REJECTION', 'Department Rejection'),
        ('SYSTEM', 'System Message'),
        ('REMINDER', 'Reminder'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    title = models.CharField(max_length=255)
    message = models.TextField()
    notification_type = models.CharField(max_length=20, choices=NOTIFICATION_TYPES)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    read_at = models.DateTimeField(null=True, blank=True)
    related_clearance = models.ForeignKey(ClearanceRequest, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} - {self.user.username}"


class ActivityLog(models.Model):
    """Model for audit logging"""
    ACTION_CHOICES = [
        ('LOGIN', 'User Login'),
        ('LOGOUT', 'User Logout'),
        ('REQUEST_CREATED', 'Clearance Request Created'),
        ('REQUEST_APPROVED', 'Clearance Approved'),
        ('REQUEST_REJECTED', 'Clearance Rejected'),
        ('CERTIFICATE_GENERATED', 'Certificate Generated'),
        ('DOCUMENT_UPLOADED', 'Document Uploaded'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    action = models.CharField(max_length=30, choices=ACTION_CHOICES)
    description = models.TextField(blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.user.username} - {self.action} ({self.timestamp})"
