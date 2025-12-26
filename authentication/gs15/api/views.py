from .models import Student
from . serializers import StudentSerializer
from rest_framework.generics import ListAPIView, CreateAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView, ListCreateAPIView, RetrieveUpdateAPIView, RetrieveDestroyAPIView

class StudentListView(ListAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class CreateStudentAPI(CreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class RetrieveStudentAPI(RetrieveAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class UpdateStudentAPI(UpdateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class DestroyStudentAPI(DestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class LCStudentAPI(ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class RUStudentAPI(RetrieveUpdateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class RDStudentAPI(RetrieveDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer



