from django.urls import path
from core import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),

    # Authentication
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Student URLs
    path('dashboard/', views.student_dashboard, name='student_dashboard'),
    path('start-clearance/', views.start_clearance, name='start_clearance'),
    path('clearance-details/', views.clearance_details, name='clearance_details'),
    path('notifications/', views.view_notifications, name='view_notifications'),
    path('download-certificate/', views.download_certificate, name='download_certificate'),

    # Department URLs
    path('department-dashboard/', views.department_dashboard, name='department_dashboard'),
    path('approve/<int:clearance_id>/', views.approve_clearance, name='approve_clearance'),

    # Admin URLs
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('blockchain-logs/', views.blockchain_logs, name='blockchain_logs'),
    path('blockchain-logs/<str:tx_hash>/', views.blockchain_detail, name='blockchain_detail'),

    # API URLs
    path('api/notifications/', views.get_notifications, name='api_notifications'),
]
