from django.contrib import admin
from django.urls import path,include
from .views import upload_file

urlpatterns = [
    path('admin/', admin.site.urls),
    path("",upload_file, name="home")
]