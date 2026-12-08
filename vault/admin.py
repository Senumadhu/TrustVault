
from django.contrib import admin
from .models import Document, DocumentShare, AuditLog


class ReadOnlyAdmin(admin.ModelAdmin):

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Document)
class DocumentAdmin(ReadOnlyAdmin):

    list_display = (
        "id",
        "title",
        "owner",
        "uploaded_at",
    )

    search_fields = (
        "title",
        "owner__username",
    )

    list_filter = ("uploaded_at",)

    exclude = ("file",)


@admin.register(DocumentShare)
class DocumentShareAdmin(ReadOnlyAdmin):

    list_display = (
        "document",
        "shared_with",
        "permission",
        "created_at",
    )

    list_filter = ("permission", "created_at")

    search_fields = (
        "document__title",
        "shared_with__username",
    )


@admin.register(AuditLog)
class AuditLogAdmin(ReadOnlyAdmin):

    list_display = (
        "id",
        "actor_id",
        "document_id",
        "target_user_id",
        "action",
        "timestamp",
        "event_hash",
    )

    list_filter = (
        "action",
        "timestamp",
    )

    search_fields = (
        "=actor_id",
        "=document_id",
        "=target_user_id",
        "event_hash",
    )

    fields = (
        "actor_id",
        "document_id",
        "target_user_id",
        "action",
        "details",
        "timestamp",
        "previous_hash",
        "event_hash",
    )

    readonly_fields = fields

    list_select_related = False
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin

User = get_user_model()

admin.site.unregister(User)


@admin.register(User)
class ProtectedUserAdmin(UserAdmin):

    def has_delete_permission(self, request, obj=None):
        return False
