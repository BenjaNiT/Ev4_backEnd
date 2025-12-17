from django.shortcuts import render
from django.http import JsonResponse
from django.http import HttpResponse

from .models import Reserva
from .serializers import ReservaSerializer

from rest_framework.response import Response
from rest_framework import status
# DECORADOR
from rest_framework.decorators import api_view

# Create your views here.
# TEMPLATES
def index(request):
    return render(request, "index.html")


# API
@api_view(['GET','POST'])
def  lista_reserva(request):
    if request.method == 'GET':
        reservas = Reserva.objects.all()
        serializer = ReservaSerializer(reservas, many= True)
        return Response(serializer.data)
    
    if request.method == 'POST':
        serializer = ReservaSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
# EDITAR, BORRAR por id
@api_view(['GET', 'PUT', 'DELETE'])
def detalles_reserva(request, pk):
    try:
        reservas = Reserva.objects.get(pk=pk)
    except Reserva.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        serializer = ReservaSerializer(reservas)
        return Response(serializer.data)
    
    if request.method == 'PUT':
        serializer = ReservaSerializer(reservas, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    if request.method == 'DELETE':
        reservas.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
