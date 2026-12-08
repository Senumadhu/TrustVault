
from pathlib import Path

from django import forms
from django.contrib.auth import get_user_model

from .models import Document, DocumentShare

User = get_user_model()


class DocumentUploadForm(forms.ModelForm):

    class Meta:
        model = Document
        fields = ["title", "file"]

    def clean_file(self):

        uploaded_file = self.cleaned_data["file"]

        max_size = 10 * 1024 * 1024

        if uploaded_file.size > max_size:
            raise forms.ValidationError(
                "File size must not exceed 10 MB."
            )

        if uploaded_file.size == 0:
            raise forms.ValidationError(
                "Empty files are not allowed."
            )

        extension = Path(uploaded_file.name).suffix.lower()

        allowed_signatures = {
            ".pdf": (b"%PDF-",),
            ".png": (b"\x89PNG\r\n\x1a\n",),
            ".jpg": (b"\xff\xd8\xff",),
            ".jpeg": (b"\xff\xd8\xff",),
        }

        if extension not in allowed_signatures:
            raise forms.ValidationError(
                "Only PDF, PNG, JPG and JPEG files are allowed."
            )

        header = uploaded_file.read(8)
        uploaded_file.seek(0)

        if not any(
            header.startswith(signature)
            for signature in allowed_signatures[extension]
        ):
            raise forms.ValidationError(
                "Invalid file content or file type."
            )

        return uploaded_file


class DocumentShareForm(forms.ModelForm):

    class Meta:
        model = DocumentShare
        fields = ["shared_with", "permission"]

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        if user is not None:
            self.fields["shared_with"].queryset = (
                User.objects.exclude(pk=user.pk)
            )
