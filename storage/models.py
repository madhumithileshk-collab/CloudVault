from django.db import models
from django.contrib.auth.models import User
from pathlib import Path

class StoredFile(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="stored_files")
    title = models.CharField(max_length=180)
    file = models.FileField(upload_to="user_uploads/%Y/%m/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    @property
    def extension(self):
        return Path(self.title).suffix.lower().replace(".", "") or "file"

    @property
    def size_label(self):
        size = self.file.size
        for unit in ("B", "KB", "MB", "GB"):
            if size < 1024 or unit == "GB":
                return f"{size:.1f} {unit}" if unit != "B" else f"{size} B"
            size /= 1024
