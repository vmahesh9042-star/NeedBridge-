from django.urls import path
from .views import (RegisterView, LoginView, MeView, CategoryListView, SeedCategoriesView,
 ResourceListCreateView, RequestListCreateView, RequestDetailView, AcceptRequestView,
 RequestStatusView, ReportCreateView, DashboardView, FlaggedRequestsView)
urlpatterns = [
 path("auth/register/", RegisterView.as_view(), name="register"),
 path("auth/login/", LoginView.as_view(), name="login"),
 path("auth/me/", MeView.as_view(), name="me"),
 path("categories/", CategoryListView.as_view(), name="categories"),
 path("categories/seed/", SeedCategoriesView.as_view(), name="seed-categories"),
 path("resources/", ResourceListCreateView.as_view(), name="resources"),
 path("requests/", RequestListCreateView.as_view(), name="requests"),
 path("requests/<int:pk>/", RequestDetailView.as_view(), name="request-detail"),
 path("requests/<int:pk>/accept/", AcceptRequestView.as_view(), name="accept-request"),
 path("requests/<int:pk>/status/", RequestStatusView.as_view(), name="request-status"),
 path("reports/", ReportCreateView.as_view(), name="reports"),
 path("dashboard/", DashboardView.as_view(), name="dashboard"),
 path("admin/flagged-requests/", FlaggedRequestsView.as_view(), name="flagged-requests"),
]
