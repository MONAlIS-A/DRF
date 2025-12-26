from django.urls import path
from app.views import index, student

urlpatterns =[
    path('index/', index),
    path('student/', student),
]