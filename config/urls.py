
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', include('home.urls')),
    path('downloads/', include('downloads.urls')),
    path('about/', include('about.urls')),
    path('features/', include('features.urls')),
    path('documentation/', include('documentation.urls')),
]
