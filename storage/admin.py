from django.contrib import admin
from .models import StoredFile

@admin.register(StoredFile)
class StoredFileAdmin(admin.ModelAdmin):
    list_display = ("title", "owner", "uploaded_at")
    search_fields = ("title", "owner__username")
