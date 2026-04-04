from django.urls import path
from .views import ProviderCreateView, UsageListView, DashboardView

urlpatterns = [
    path("", ProviderCreateView.as_view(), name="providers"),
    path("usage/", UsageListView.as_view(), name="usage"),
    path("dashboard/", DashboardView.as_view(), name="dashboard"),
]