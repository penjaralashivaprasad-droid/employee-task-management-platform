from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count
from django.utils.timezone import now

from .forms import SignupForm, ProjectForm, TaskForm
from .models import User, Project, Task, Notification
from .decorators import role_required

import csv
from django.http import HttpResponse



# AUTHENTICATION VIEWS

def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully')
            return redirect('core:dashboard')
        messages.error(request, 'Please correct the errors below')
    else:
        form = SignupForm()

    return render(request, 'core/signup.html', {'form': form})


def login_view(request):
    next_url = request.GET.get('next')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        next_url = request.POST.get('next')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)

            if next_url:
                return redirect(next_url)

            return (
                redirect('core:project_list')
                if user.role in ['ADMIN', 'MANAGER']
                else redirect('core:task_list')
            )

        messages.error(request, 'Invalid username or password')

    return render(request, 'core/login.html', {'next': next_url})


def logout_view(request):
    logout(request)
    messages.success(request, 'Logged out successfully')
    return redirect('core:login')


@login_required
def dashboard(request):
    return render(request, 'core/dashboard.html')



# ADMIN DASHBOARD

@login_required
@role_required(['ADMIN'])
def admin_dashboard(request):
    data = (
        Task.objects
        .values('status')
        .annotate(count=Count('id'))
        .order_by('status')
    )

    context = {
        'labels': [item['status'] for item in data],
        'values': [item['count'] for item in data],
    }

    return render(request, 'core/dashboard/admin_dashboard.html', context)



# PROJECT VIEWS

@login_required
@role_required(['ADMIN', 'MANAGER'])
def project_list(request):
    projects = Project.objects.all().order_by('-id')
    return render(request, 'core/project_list.html', {'projects': projects})


@login_required
@role_required(['ADMIN', 'MANAGER'])
def project_create(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.created_by = request.user
            project.save()
            messages.success(request, 'Project created successfully')
            return redirect('core:project_list')
    else:
        form = ProjectForm()

    return render(request, 'core/project_form.html', {
        'form': form,
        'mode': 'create'
    })


@login_required
@role_required(['ADMIN', 'MANAGER'])
def project_update(request, pk):
    project = get_object_or_404(Project, pk=pk)
    form = ProjectForm(request.POST or None, instance=project)

    if form.is_valid():
        form.save()
        messages.success(request, 'Project updated successfully')
        return redirect('core:project_list')

    return render(request, 'core/project_form.html', {
        'form': form,
        'mode': 'update'
    })


@login_required
@role_required(['ADMIN', 'MANAGER'])
def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)

    if request.method == 'POST':
        project.delete()
        messages.success(request, 'Project deleted successfully')
        return redirect('core:project_list')

    return render(request, 'core/project_confirm_delete.html', {
        'project': project
    })



# TASK VIEWS

@login_required
def task_list(request):
    tasks = (
        Task.objects.all()
        if request.user.role in ['ADMIN', 'MANAGER']
        else Task.objects.filter(assigned_to=request.user)
    ).order_by('-id')

    return render(request, 'core/task_list.html', {'tasks': tasks})


@login_required
@role_required(['ADMIN', 'MANAGER'])
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.created_by = request.user
            task.save()
            messages.success(request, 'Task created successfully')
            return redirect('core:task_list')
    else:
        form = TaskForm()

    return render(request, 'core/task_form.html', {
        'form': form,
        'mode': 'create'
    })


@login_required
def task_update_status(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.user.role == 'EMPLOYEE' and task.assigned_to != request.user:
        messages.error(request, 'You are not allowed to update this task')
        return redirect('core:task_list')

    if request.method == 'POST':
        status = request.POST.get('status')
        if status:
            task.status = status
            task.save()
            messages.success(request, 'Task status updated')
        return redirect('core:task_list')

    return render(request, 'core/task_status_form.html', {'task': task})


@login_required
@role_required(['ADMIN', 'MANAGER'])
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted successfully')
        return redirect('core:task_list')

    return render(request, 'core/task_confirm_delete.html', {'task': task})



# NOTIFICATIONS

@login_required
def my_notifications(request):
    notifications = (
        Notification.objects
        .filter(user=request.user)
        .order_by('-created_at')
    )

    #  Mark all unread notifications as read
    Notification.objects.filter(
        user=request.user,
        is_read=False
    ).update(is_read=True)

    return render(request, 'core/notifications.html', {
        'notifications': notifications
    })




# ADMIN ANALYTICS

@login_required
@role_required(['ADMIN'])
def admin_analytics(request):
    context = {
        'total_projects': Project.objects.count(),
        'total_tasks': Task.objects.count(),
        'completed_tasks': Task.objects.filter(status='COMPLETED').count(),
        'overdue_tasks': Task.objects.filter(
            deadline__lt=now().date(),
            status__in=['PENDING', 'IN_PROGRESS']
        ).count(),
        'tasks_per_user': (
            Task.objects
            .values('assigned_to__username')
            .annotate(count=Count('id'))
            .order_by('-count')
        ),
    }

    return render(request, 'core/dashboard/admin_analytics.html', context)





# REPORT VIEWS 

@login_required
@role_required(['ADMIN', 'MANAGER'])
def report_dashboard(request):
    from .models import Report

    reports = Report.objects.filter(
        generated_by=request.user
    ).order_by('-created_at')

    return render(
        request,
        'core/reports/report_dashboard.html',
        {'reports': reports}
    )


@login_required
@role_required(['ADMIN', 'MANAGER'])
def export_tasks_csv(request):
    import csv
    from django.http import HttpResponse
    from .models import Task, Report

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = (
        'attachment; filename="tasks_report.csv"'
    )

    writer = csv.writer(response)
    writer.writerow([
        'Title', 'Project', 'Assigned To',
        'Status', 'Priority', 'Deadline'
    ])

    tasks = Task.objects.all()

    for task in tasks:
        writer.writerow([
            task.title,
            task.project.name,
            task.assigned_to.username,
            task.status,
            task.priority,
            task.deadline
        ])

    # Save report record
    Report.objects.create(
        generated_by=request.user,
        report_type='CUSTOM',
        file_path='tasks_report.csv'
    )

    return response
