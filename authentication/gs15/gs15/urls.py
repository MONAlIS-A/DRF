from django.contrib import admin
from django.urls import path
from api import views

urlpatterns = [
    path('admin/', admin.site.urls),
    # path('stuapi/', views.StudentListView.as_view()),
    # path('stuapi/', views.CreateStudentAPI.as_view()),
    # path('stuapi/<int:pk>/', views.RetrieveStudentAPI.as_view()),
    # path('stuapi/<int:pk>/', views.UpdateStudentAPI.as_view()),
    # path('stuapi/<int:pk>/', views.DestroyStudentAPI.as_view()),
    path('stuapi/', views.LCStudentAPI.as_view()),
    # path('stuapi/<int:pk>/', views.RUStudentAPI.as_view()),
    path('stuapi/<int:pk>/', views.RDStudentAPI.as_view()),


]
