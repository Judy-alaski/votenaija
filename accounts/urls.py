from django.urls import path
from .views import register, update_pvc

urlpatterns = [
    path('register/', register, name='register'),
    path('update-pvc/', update_pvc, name='update_pvc'),
    
]