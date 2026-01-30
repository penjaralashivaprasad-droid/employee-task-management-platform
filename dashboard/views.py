from django.shortcuts import render
from django.contrib.auth.decorators import login_required, user_passes_test
import pandas as pd
from core.models import Task, Project


def is_admin(user):
    return user.is_superuser or user.groups.filter(name="Admin").exists()


@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    # Fetch all tasks
    tasks = Task.objects.select_related("project", "assigned_to").all()

    # Convert QuerySet to DataFrame
    rows = []
    for t in tasks:
        rows.append({
            "id": t.id,
            "project": t.project.name,
            "assigned_to": t.assigned_to.username,
            "status": t.status,
            "priority": t.priority,
            "deadline": t.deadline,
            "is_overdue": t.is_overdue(),
        })

    df = pd.DataFrame(rows)

    # ---------- KPI 1: Tasks by Status ----------
    tasks_by_status = {}
    if not df.empty:
        tasks_by_status = df.groupby("status").size().to_dict()

    # ---------- KPI 2: Overdue Tasks ----------
    overdue_count = 0
    if not df.empty:
        overdue_count = int(df["is_overdue"].sum())

    # ---------- KPI 3: Project Completion % ----------
    project_completion = []

    projects = Project.objects.all()

    for project in projects:
        project_tasks = df[df["project"] == project.name]

        if len(project_tasks) == 0:
            completion = 0
        else:
            completed = len(project_tasks[project_tasks["status"] == "completed"])
            completion = int((completed / len(project_tasks)) * 100)

        project_completion.append({
            "project": project.name,
            "completion": completion,
            "total_tasks": len(project_tasks),
            "completed_tasks": int(len(project_tasks[project_tasks["status"] == "completed"]))
        })

    context = {
        "tasks_by_status": tasks_by_status,
        "overdue_count": overdue_count,
        "project_completion": project_completion,
    }

    return render(request, "dashboard/admin_dashboard.html", context)
