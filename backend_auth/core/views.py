# core/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

class ProtectedView(APIView):
    # Esta ruta verifica el token que envía React
    permission_classes = [IsAuthenticated] 

    def get(self, request):
        content = {
            'message': f'¡Bienvenido, {request.user.username}! Has accedido a una ruta segura con éxito.'
        }
        return Response(content)