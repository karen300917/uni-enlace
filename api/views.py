from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def ping(request):
    return Response({
        "message": "Uni-enlace API funcionando",
        "proyecto": "Plataforma Universitaria de Asesorías y Localización Docente",
        "api": "Uni-enlace"
    })
