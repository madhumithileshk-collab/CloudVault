from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.http import FileResponse, Http404
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum
from .forms import UploadForm
from .models import StoredFile

def home(request):
    return redirect("dashboard") if request.user.is_authenticated else redirect("login")

def register(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Your CloudVault account is ready.")
        return redirect("dashboard")
    return render(request, "storage/register.html", {"form": form})

@login_required
def dashboard(request):
    files = StoredFile.objects.filter(owner=request.user).order_by("-uploaded_at")
    total_bytes = sum(item.file.size for item in files)
    used_mb = total_bytes / (1024 * 1024)
    return render(request, "storage/dashboard.html", {
        "files": files,
        "file_count": files.count(),
        "used_mb": round(used_mb, 2),
        "upload_form": UploadForm(),
    })

@login_required
def upload_file(request):
    if request.method != "POST":
        return redirect("dashboard")
    form = UploadForm(request.POST, request.FILES)
    if form.is_valid():
        item = form.save(commit=False)
        item.owner = request.user
        item.title = request.FILES["file"].name
        item.save()
        messages.success(request, "File uploaded successfully.")
    else:
        for error in form.errors.values():
            messages.error(request, " ".join(error))
    return redirect("dashboard")

@login_required
def delete_file(request, pk):
    item = get_object_or_404(StoredFile, pk=pk, owner=request.user)
    if request.method == "POST":
        item.file.delete(save=False)
        item.delete()
        messages.success(request, "File deleted.")
    return redirect("dashboard")

@login_required
def download_file(request, pk):
    item = get_object_or_404(StoredFile, pk=pk, owner=request.user)
    try:
        return FileResponse(item.file.open("rb"), as_attachment=True, filename=item.title)
    except FileNotFoundError:
        raise Http404("The stored file could not be found.")
