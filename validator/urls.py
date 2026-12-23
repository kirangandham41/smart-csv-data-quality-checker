
from django.urls import path
from django.contrib.auth import views as auth_views

from . import views
from . import admin_stats


urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('register/', views.register, name='register'),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='validator/login.html',
            redirect_authenticated_user=True
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(next_page='login'),
        name='logout'
    ),

    path('upload/', views.upload_csv, name='upload_csv'),

    path(
        'results/<int:file_id>/',
        views.validation_results,
        name='validation_results'
    ),

    path(
        'download-invalid/<int:file_id>/',
        views.download_invalid_records,
        name='download_invalid_records'
    ),

    path(
        'download-report/<int:file_id>/',
        views.download_complete_report,
        name='download_complete_report'
    ),

    path(
        'delete/<int:file_id>/',
        views.delete_upload,
        name='delete_upload'
    ),

    path(
        'download-dashboard-pdf/',
        views.download_dashboard_pdf,
        name='download_dashboard_pdf'
    ),

    path(
        'admin-dashboard/',
        admin_stats.admin_dashboard,
        name='admin_dashboard'
    ),
]
