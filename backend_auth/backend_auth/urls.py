# backend_auth/urls.py
from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
# Importa la vista de bienvenida
from . import views 

urlpatterns = [
    
    path('', views.welcome_view, name='welcome'), 
    
    path('admin/', admin.site.urls),
    
    # Rutas de autenticación JWT (Login)
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Rutas de la app core
    path('api/', include('core.urls')), 
]