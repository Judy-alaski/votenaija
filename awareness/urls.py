from django.urls import path
from .views import campaign

urlpatterns = [
    path('campaign/', campaign, name='campaign'),
]