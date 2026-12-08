from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path(
        "register/",
        views.register_view,
        name="register"
    ),

    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="registration/login.html"
        ),
        name="login"
    ),

    path(
        "logout/",
        auth_views.LogoutView.as_view(),
        name="logout"
    ),

    path(
        "dashboard/",
        views.dashboard_view,
        name="dashboard"
    ),

    path(
        "upload/",
        views.upload_document_view,
        name="upload_document"
    ),

    path(
        "documents/<int:document_id>/share/",
        views.share_document_view,
        name="share_document"
    ),

    path(
        "documents/<int:document_id>/delete/",
        views.delete_document_view,
        name="delete_document"
    ),

    path(
        "documents/<int:document_id>/<str:action>/",
        views.secure_document_access,
        name="secure_document_access"
    ),

    path(
        "documents/<int:document_id>/revoke/<int:share_id>/",
        views.revoke_share_view,
        name="revoke_share"
    ),

        path(
        "audit-logs/",
        views.owner_audit_view,
        name="owner_audit"
    ),

    
]