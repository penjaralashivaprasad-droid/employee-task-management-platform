from django.shortcuts import render
from core.models import Notification

def my_notifications(request):
    notifications = Notification.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(request, 'core/employee/notifications.html', {
        'notifications': notifications
    })
