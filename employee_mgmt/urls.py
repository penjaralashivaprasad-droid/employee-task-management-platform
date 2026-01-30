from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),

    # Dashboard app URLs
    path("dashboard/", include("dashboard.urls")),
]
