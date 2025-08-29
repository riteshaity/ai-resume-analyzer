from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse

# Function to handle the root URL "/"
def home(request):
    return JsonResponse({"message": "Welcome to AI Resume Optimizer API!"})

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("resume_optimizer.urls")),
    path("", home),  # Add this line to handle "/"
]
