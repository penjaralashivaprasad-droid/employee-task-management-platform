from django.urls import path
from django.contrib.auth import views as auth_views
from django.urls import reverse_lazy
from . import views

app_name = 'core'

urlpatterns = [

    
    # AUTH URLS
    
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),

    
    # PASSWORD RESET
   
    path(
        'password-reset/',
        auth_views.PasswordResetView.as_view(
            template_name='core/password_reset.html',
            email_template_name='core/password_reset_email.html',
            subject_template_name='core/password_reset_subject.txt',
            success_url=reverse_lazy('core:password_reset_done')
        ),
        name='password_reset'
    ),
    path(
        'password-reset/done/',
        auth_views.PasswordResetDoneView.as_view(
            template_name='core/password_reset_done.html'
        ),
        name='password_reset_done'
    ),
    path(
        'reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='core/password_reset_confirm.html',
            success_url=reverse_lazy('core:login')
        ),
        name='password_reset_confirm'
    ),
    path(
        'reset/done/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name='core/password_reset_complete.html'
        ),
        name='password_reset_complete'
    ),

    
    # PROJECT URLS
   
    path('projects/', views.project_list, name='project_list'),
    path('projects/create/', views.project_create, name='project_create'),
    path('projects/<int:pk>/update/', views.project_update, name='project_update'),
    path('projects/<int:pk>/delete/', views.project_delete, name='project_delete'),

    
    # TASK URLS
    
    path('tasks/', views.task_list, name='task_list'),
    path('tasks/create/', views.task_create, name='task_create'),
    path('tasks/<int:pk>/status/', views.task_update_status, name='task_update_status'),

    
    # DASHBOARD & NOTIFICATIONS
   
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('notifications/', views.my_notifications, name='notifications'),
]

# REPORT URLS
path('reports/', views.report_dashboard, name='report_dashboard'),
path('reports/tasks/csv/', views.export_tasks_csv, name='export_tasks_csv'),
