# backend_auth/views.py
from django.http import JsonResponse

def welcome_view(request):
    """Responde a la ruta raíz para evitar el 404."""
    return JsonResponse({'message': 'Bienvenido a la API de Django. Usa /api/token/ para el login.'})