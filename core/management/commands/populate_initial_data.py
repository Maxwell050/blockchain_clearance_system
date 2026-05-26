"""
Management command to populate initial data
Run with: python manage.py populate_initial_data
"""

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core.models import Department, Student


class Command(BaseCommand):
    help = 'Populate initial departments and users'

    def handle(self, *args, **options):
        # Create departments
        departments_data = [
            {
                'department_code': 'LIB',
                'department_name': 'LIBRARY',
                'officer_name': 'Mrs. Sarah Johnson',
                'officer_email': 'sarah.johnson@university.edu'
            },
            {
                'department_code': 'FIN',
                'department_name': 'FINANCE',
                'officer_name': 'Mr. James Smith',
                'officer_email': 'james.smith@university.edu'
            },
            {
                'department_code': 'HST',
                'department_name': 'HOSTEL',
                'officer_name': 'Ms. Emily Davis',
                'officer_email': 'emily.davis@university.edu'
            },
            {
                'department_code': 'ICT',
                'department_name': 'ICT',
                'officer_name': 'Mr. David Wilson',
                'officer_email': 'david.wilson@university.edu'
            },
            {
                'department_code': 'EXM',
                'department_name': 'EXAMINATIONS',
                'officer_name': 'Ms. Jennifer Brown',
                'officer_email': 'jennifer.brown@university.edu'
            },
            {
                'department_code': 'FAC',
                'department_name': 'FACULTY',
                'officer_name': 'Dr. Michael Taylor',
                'officer_email': 'michael.taylor@university.edu'
            },
            {
                'department_code': 'ALM',
                'department_name': 'ALUMNI',
                'officer_name': 'Mr. Robert Anderson',
                'officer_email': 'robert.anderson@university.edu'
            },
            {
                'department_code': 'SPT',
                'department_name': 'SPORTS',
                'officer_name': 'Ms. Lisa Martinez',
                'officer_email': 'lisa.martinez@university.edu'
            },
        ]

        for dept_data in departments_data:
            dept, created = Department.objects.get_or_create(**dept_data)
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created department: {dept.department_name}'))
            else:
                self.stdout.write(f'Department already exists: {dept.department_name}')

        self.stdout.write(self.style.SUCCESS('Initial data population completed!'))
