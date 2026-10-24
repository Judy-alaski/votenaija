from django.urls import path
from .views import statistics

app_name = "election_analytics"

urlpatterns = [

    path(
        "statistics/",
        statistics,
        name="statistics"
    ),

]