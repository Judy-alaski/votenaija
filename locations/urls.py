from django.urls import path
from .views import state_detail, search_pu, state_list, lga_detail, ward_detail

app_name = "locations"

urlpatterns = [
    path('states/', state_list, name='state_list'),
    path('state/<int:id>/', state_detail, name='state_detail'),
    path('search/', search_pu, name='search_pu'),
    path('lga/<int:id>/', lga_detail, name='lga_detail'),
    path('ward/<int:id>/', ward_detail, name='ward_detail'),
]
