from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.decorators import api_view
from . serializers import StudentSerializer
from . models import Student

# Create your views here.

@api_view(['GET', 'POST'])
def index(request):
    courses={
        'course_name' : 'DRF',
        'topics' : ['get', 'put', 'patch']
    }
    if request.method == 'GET':
        print('GET')
        return Response(courses)
    
    elif request.method == 'POST':
        print('POST')
        return Response(courses)
    
    elif request.method == 'PUT':
        print('PUT')
        return Response(courses)

@api_view(['GET', 'POST', 'PUT', 'PATCH', 'DELETE'])    
def student(request):
    if request.method == 'GET':
        obj = Student.objects.all()
        serializer = StudentSerializer(obj, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        data = request.data
        serializer = StudentSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    
    elif request.method == 'PUT': # full update 
        data = request.data
        obj = Student.objects.get(id=data['id'])
        serializer = StudentSerializer(obj, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    
    elif request.method =='PATCH': # partial update 
        data = request.data
        obj = Student.objects.get(id=data['id'])
        serializer = StudentSerializer(obj, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    else:
        data = request.data
        obj = Student.objects.get(id=data['id'])
        obj.delete()
        return Response({'message':'Delete Successfully'})
