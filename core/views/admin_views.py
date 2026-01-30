import json
from django.db.models import Count
from django.shortcuts import render
from core.models import Task

def admin_dashboard(request):
    task_stats = (
        Task.objects.values('status')
        .annotate(count=Count('id'))
    )

    labels = [item['status'] for item in task_stats]
    values = [item['count'] for item in task_stats]

    context = {
        'labels': json.dumps(labels),
        'values': json.dumps(values),
        'total_tasks': Task.objects.count(),
    }
    return render(request, 'core/dashboard/admin_dashboard.html', context)
