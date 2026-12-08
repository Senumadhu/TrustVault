from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.http import FileResponse, HttpResponseForbidden
from django.db import transaction
from django.views.decorators.http import require_POST
from pathlib import Path


from .models import Document, DocumentShare, AuditLog
from .forms import DocumentUploadForm, DocumentShareForm

def record_audit_event(actor, action, document=None, target_user=None, details=None):
    AuditLog.objects.create(
        actor=actor,
        action=action,
        document=document,
        target_user=target_user,
        details=details or {}
    )

def register_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")
    else:
        form = UserCreationForm()

    return render(
        request,
        "vault/register.html",
        {"form": form}
    )


@login_required
def dashboard_view(request):
    documents = Document.objects.filter(
        owner=request.user
    ).order_by("-uploaded_at")

    shared_documents = DocumentShare.objects.filter(
        shared_with=request.user
    ).select_related(
        "document", "document__owner"
    ).order_by("-created_at")

    return render(
        request,
        "vault/dashboard.html",
        {
            "documents": documents,
            "shared_documents": shared_documents,
        }
    )
@login_required
@transaction.atomic
def upload_document_view(request):
    if request.method == "POST":
        form = DocumentUploadForm(request.POST, request.FILES)

        if form.is_valid():
            document = form.save(commit=False)
            document.owner = request.user
            try:
                document.save()

                record_audit_event(
                    actor=request.user,
                    action="upload",
                    document=document,
                    details={"title": document.title}
                )

            except Exception:
                if document.file and document.file._committed:
                    document.file.storage.delete(document.file.name)

                raise

            messages.success(request, "Document uploaded successfully!")
            return redirect("dashboard")

    else:
        form = DocumentUploadForm()

    return render(
        request,
        "vault/upload.html",
        {"form": form}
    )


@login_required
@transaction.atomic
def secure_document_access(request, document_id, action):

    if action not in ["view", "download"]:
        return HttpResponseForbidden("Invalid action")

    document = get_object_or_404(
        Document,
        pk=document_id
    )

    if document.owner_id == request.user.id:
        allowed = True

    else:
        share = DocumentShare.objects.filter(
            document=document,
            shared_with=request.user
        ).first()

        allowed = False

        if share:
            if action == "view":
                allowed = share.permission in ["view", "download"]

            elif action == "download":
                allowed = share.permission == "download"

    if not allowed:
        return HttpResponseForbidden(
            "You are not authorized to access this document."
        )

    extension = Path(document.file.name).suffix.lower()

    allowed_types = {
        ".pdf": "application/pdf",
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
    }

    if extension not in allowed_types:
        return HttpResponseForbidden(
            "Unsupported file type."
        )

    file_handle = document.file.open("rb")

    try:
        record_audit_event(
            actor=request.user,
            action=action,
            document=document,
            details={"access_type": action}
        )
    except Exception:
        file_handle.close()
        raise

    response = FileResponse(
        file_handle,
        as_attachment=(action == "download"),
        filename=Path(document.file.name).name,
        content_type=allowed_types[extension]
    )

    response["X-Content-Type-Options"] = "nosniff"

    response["Cache-Control"] = (
        "private, no-store, no-cache, "
        "must-revalidate, max-age=0"
    )

    response["Pragma"] = "no-cache"

    response["Expires"] = "0"

    response["Content-Security-Policy"] = (
        "default-src 'none'; sandbox"
    )

    response["X-Frame-Options"] = "DENY"

    response["Referrer-Policy"] = "no-referrer"

    return response


@login_required
@transaction.atomic
def share_document_view(request, document_id):

    document = get_object_or_404(
        Document,
        pk=document_id,
        owner=request.user
    )

    if request.method == "POST":
        form = DocumentShareForm(
            request.POST,
            user=request.user
        )

        if form.is_valid():
            DocumentShare.objects.update_or_create(
                document=document,
                shared_with=form.cleaned_data["shared_with"],
                defaults={
                    "permission": form.cleaned_data["permission"]
                }
            )
            record_audit_event(
                actor=request.user,
                action="share",
                document=document,
                target_user=form.cleaned_data["shared_with"],
                details={"permission": form.cleaned_data["permission"]}
            )

            messages.success(
                request,
                "Document shared successfully!"
            )

            return redirect("dashboard")

    else:
        form = DocumentShareForm(user=request.user)

    return render(
        request,
        "vault/share.html",
        {
            "form": form,
            "document": document
        }
    )
@login_required
@transaction.atomic
def revoke_share_view(request, document_id, share_id):

    if request.method != "POST":
        return HttpResponseForbidden("Invalid request")

    share = get_object_or_404(
        DocumentShare,
        pk=share_id,
        document_id=document_id,
        document__owner=request.user
    )

    record_audit_event(
        actor=request.user,
        action="revoke",
        document=share.document,
        target_user=share.shared_with,
        details={"permission": share.permission}
    )

    share.delete()

    messages.success(
        request,
        "Document access revoked successfully!"
    )

    return redirect("dashboard")


@login_required
def owner_audit_view(request):

    owned_document_ids = Document.objects.filter(
        owner=request.user
    ).values_list("id", flat=True)

    deleted_document_ids = AuditLog.objects.filter(
        actor=request.user,
        action="delete"
    ).values_list("document_id", flat=True)

    document_ids = set(owned_document_ids) | set(deleted_document_ids)

    audit_logs = AuditLog.objects.filter(
        document_id__in=document_ids
    ).order_by("-id")

    return render(
        request,
        "vault/audit_logs.html",
        {"audit_logs": audit_logs}
    )


@login_required
@require_POST
@transaction.atomic
def delete_document_view(request, document_id):

    document = get_object_or_404(
        Document,
        pk=document_id,
        owner=request.user
    )

    storage = document.file.storage
    file_name = document.file.name

    record_audit_event(
        actor=request.user,
        action="delete",
        document=document,
        details={
            "title": document.title,
            "owner_id": request.user.id
        }
    )

    document.delete()

    transaction.on_commit(
        lambda: storage.delete(file_name),
        robust=True
    )

    messages.success(
        request,
        "Document deleted successfully!"
    )

    return redirect("dashboard")




