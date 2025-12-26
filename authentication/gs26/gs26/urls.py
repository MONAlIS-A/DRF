from django.contrib import admin
from django.urls import path, include
from api import views 
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from api.auth import CustomAuthToken

# Create a router object
router = DefaultRouter()
# Register StudentViewSet with the router
router.register('studentapi', views.StudentModelViewSet, basename='student')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(router.urls)),
    path('gettoken/', CustomAuthToken.as_view()),
]
