from django.shortcuts import render, redirect
from .forms import UploadForm
from .models import FileUpload


def upload_file(request):

    if request.method == "POST":

        form = UploadForm(request.POST, request.FILES)

        if form.is_valid():
            try:
                form.save()
                return redirect("home")
            except Exception as e:
                print(f"Upload error: {e}")
                form.add_error('file', f"Upload failed: {str(e)}")

    else:
        form = UploadForm()

    files = FileUpload.objects.all()

    return render(request,"upload.html",{
        "form":form,
        "files":files
    })