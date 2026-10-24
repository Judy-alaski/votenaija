from django.urls import path
from .views import campaign

app_name = "awareness"

urlpatterns = [
    path('campaign/', campaign, name='campaign'),
]