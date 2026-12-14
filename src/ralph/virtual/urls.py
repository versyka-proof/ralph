from django.urls import path

from ralph.virtual.cloudsync import cloud_sync_router

urlpatterns = [
    path(
        "cloudsync/<int:cloud_provider_id>/",
        cloud_sync_router,
        name="cloud-sync-router",
    ),
]
