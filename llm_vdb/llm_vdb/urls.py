from django.contrib import admin
from django.urls import path, include


urlpatterns = [
    path('admin/', admin.site.urls),
    path('app/', include("repo_atlas.urls"), name="repo_atlas")
]
