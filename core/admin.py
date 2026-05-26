from django.contrib import admin
from core.models import (
    Department, Student, ClearanceRequest, BlockchainRecord,
    ClearanceCertificate, Notification, ActivityLog
)


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('department_code', 'department_name', 'officer_name', 'officer_email')
    search_fields = ('department_name', 'officer_name')
    list_filter = ('created_at',)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'user', 'program', 'level', 'registration_date')
    search_fields = ('student_id', 'user__email', 'user__first_name', 'user__last_name')
    list_filter = ('program', 'level', 'registration_date')
    readonly_fields = ('registration_date',)


@admin.register(ClearanceRequest)
class ClearanceRequestAdmin(admin.ModelAdmin):
    list_display = ('student', 'department', 'status', 'requested_at', 'approved_at')
    search_fields = ('student__student_id', 'student__user__email')
    list_filter = ('status', 'department', 'requested_at')
    readonly_fields = ('requested_at', 'blockchain_hash')


@admin.register(BlockchainRecord)
class BlockchainRecordAdmin(admin.ModelAdmin):
    list_display = ('transaction_hash', 'transaction_type', 'block_number', 'timestamp')
    search_fields = ('transaction_hash',)
    list_filter = ('transaction_type', 'timestamp')
    readonly_fields = ('transaction_hash', 'timestamp')


@admin.register(ClearanceCertificate)
class ClearanceCertificateAdmin(admin.ModelAdmin):
    list_display = ('certificate_number', 'student', 'issued_date', 'is_verified')
    search_fields = ('certificate_number', 'student__student_id')
    list_filter = ('issued_date', 'is_verified')
    readonly_fields = ('issued_date',)


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'notification_type', 'is_read', 'created_at')
    search_fields = ('title', 'user__email')
    list_filter = ('notification_type', 'is_read', 'created_at')
    readonly_fields = ('created_at',)


@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'action', 'timestamp', 'ip_address')
    search_fields = ('user__email', 'action')
    list_filter = ('action', 'timestamp')
    readonly_fields = ('user', 'action', 'timestamp')
