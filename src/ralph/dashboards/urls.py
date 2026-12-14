from django.urls import path

from ralph.dashboards.views import DashboardView

urlpatterns = [
    path(
        "dashboard_view/<int:dashboard_id>/",
        DashboardView.as_view(),
        name="dashboard_view",
    ),
]
