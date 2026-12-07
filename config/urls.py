from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('relatorios/', include('relatorios.urls')),
    path('accounts/', include('django.contrib.auth.urls')),
]