from django import forms
from .models import StoredFile

class UploadForm(forms.ModelForm):
    class Meta:
        model = StoredFile
        fields = ["file"]
        widgets = {"file": forms.ClearableFileInput(attrs={"class": "file-input"})}

    def clean_file(self):
        uploaded = self.cleaned_data["file"]
        max_size = 25 * 1024 * 1024
        if uploaded.size > max_size:
            raise forms.ValidationError("Please choose a file smaller than 25 MB.")
        return uploaded
