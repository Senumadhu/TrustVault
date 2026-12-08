
from django.db import models,transaction
from django.conf import settings

import hashlib
import json
from django.utils import timezone
from django.core.exceptions import ValidationError


class Document(models.Model):

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="owned_documents"
    )

    title = models.CharField(max_length=255)

    file = models.FileField(
        upload_to="private_documents/"
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class DocumentShare(models.Model):

    PERMISSION_CHOICES = [
        ("view", "View Only"),
        ("download", "Download"),
    ]

    document = models.ForeignKey(
        Document,
        on_delete=models.CASCADE,
        related_name="shares"
    )

    shared_with = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="shared_documents"
    )

    permission = models.CharField(
        max_length=10,
        choices=PERMISSION_CHOICES
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["document", "shared_with"],
                name="unique_document_share"
            )
        ]

    def __str__(self):
        return f"{self.document.title} - {self.shared_with}"
class AuditLog(models.Model):

    ACTION_CHOICES = [
        ("upload", "Document Uploaded"),
        ("share", "Document Shared"),
        ("view", "Document Viewed"),
        ("download", "Document Downloaded"),
        ("revoke", "Access Revoked"),
        ("delete", "Document Deleted"),
    ]

    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.DO_NOTHING,
        db_constraint=False,
        null=True,
        blank=True,
        related_name="audit_actions"
    )

    document = models.ForeignKey(
        Document,
        on_delete=models.DO_NOTHING,
        db_constraint=False,
        null=True,
        blank=True,
        related_name="audit_logs"
    )

    target_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.DO_NOTHING,
        db_constraint=False,
        null=True,
        blank=True,
        related_name="received_audit_events"
    )
    
    action = models.CharField(
        max_length=20,
        choices=ACTION_CHOICES
    )

    details = models.JSONField(default=dict, blank=True)

    timestamp = models.DateTimeField(default=timezone.now)

    previous_hash = models.CharField(
        max_length=64,
        blank=True
    )

    event_hash = models.CharField(
        max_length=64,
        unique=True,
        blank=True
    )
    @transaction.atomic
    def save(self, *args, **kwargs):

        if not self._state.adding:
            raise ValidationError("Audit logs cannot be modified.")

        if not self.timestamp:
            self.timestamp = timezone.now()

        previous = AuditLog.objects.order_by("-id").first()

        self.previous_hash = (
            previous.event_hash if previous else "0" * 64
        )

        event_data = {
            "actor_id": self.actor_id,
            "document_id": self.document_id,
            "target_user_id": self.target_user_id,
            "action": self.action,
            "details": self.details,
            "timestamp": self.timestamp.isoformat(),
            "previous_hash": self.previous_hash,
        }

        event_string = json.dumps(
            event_data,
            sort_keys=True,
            separators=(",", ":")
        )

        self.event_hash = hashlib.sha256(
            event_string.encode("utf-8")
        ).hexdigest()

        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        raise ValidationError("Audit logs cannot be deleted.")

    def __str__(self):
        return f"{self.action} - {self.timestamp}"