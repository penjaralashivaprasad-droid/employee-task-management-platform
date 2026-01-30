from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver
from django.utils.timezone import now

from .models import Task, TaskHistory, Notification


@receiver(pre_save, sender=Task)
def track_task_status_change(sender, instance, **kwargs):
    if not instance.pk:
        return

    old_task = Task.objects.get(pk=instance.pk)

    if old_task.status != instance.status:
        TaskHistory.objects.create(
            task=instance,
            updated_by=instance.created_by,
            old_status=old_task.status,
            new_status=instance.status
        )

        # notify assigned user
        Notification.objects.create(
            user=instance.assigned_to,
            message=f"Task '{instance.title}' status changed to {instance.status}"
        )

@receiver(post_save, sender=Task)
def notify_task_assignment(sender, instance, created, **kwargs):
    if created and instance.assigned_to:
        Notification.objects.create(
            user=instance.assigned_to,
            message=f"You have been assigned a new task: {instance.title}"
        )


@receiver(post_save, sender=Task)
def notify_overdue_task(sender, instance, **kwargs):
    if instance.deadline < now().date() and instance.status != 'COMPLETED':
        Notification.objects.get_or_create(
            user=instance.assigned_to,
            message=f"Task '{instance.title}' is overdue!"
        )
