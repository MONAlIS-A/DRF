from django.shortcuts import render
from . serializers import StudentSerializer
from rest_framework.generics import ListAPIView
from . models import Student
from rest_framework.filters import SearchFilter


# Create your views here.
class StudentList(ListAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    filter_backends = [SearchFilter]
    # search_fields = ['city', 'name']
    search_fields = ['^name']  # name starts with given letter
    # search_fields = ['=name']  # name exactly matches with given name
    # search_fields = ['@name']  # full text search, only for postgresql
    
    
