# locations/views.py
from django.shortcuts import render, get_object_or_404
from .models import PollingUnit, State
from django.db.models import Q, Count
from .models import LGA, Ward

def state_list(request):
    states = State.objects.all()

    return render(
        request,
        'locations/state_list.html',
        {'states': states}
    )

def state_detail(request, id):
    state = get_object_or_404(
    State,
    id=id
    )
    
    lgas = state.lgas.annotate(
        ward_count=Count(
            'wards',
            distinct=True
            ),
            polling_unit_count=Count(
                'wards__polling_units',
                distinct=True
                )
    ).order_by('name')
    
    return render(
        request,
        'locations/state_detail.html',
        {
            'state': state,
            'lgas': lgas
        }
    )

def lga_detail(request, id):

    lga = get_object_or_404(
        LGA,
        id=id
    )

    wards = lga.wards.prefetch_related(
        'polling_units'
    )

    return render(
        request,
        'locations/lga_detail.html',
        {
            'lga': lga,
            'wards': wards
        }
    )

def ward_detail(request, id):

    ward = get_object_or_404(
        Ward.objects.prefetch_related(
            'polling_units'
        ),
        id=id
    )

    polling_units = ward.polling_units.all()

    return render(
        request,
        'locations/ward_detail.html',
        {
            'ward': ward,
            'polling_units': polling_units
        }
    )

def search_pu(request):

    query = request.GET.get('q', '').strip()

    results = PollingUnit.objects.none()

    if query:
        results = PollingUnit.objects.filter(
            Q(name__icontains=query) |
            Q(code__icontains=query)
        )

    return render(
        request,
        'locations/search.html',
        {
            'results': results,
            'query': query
        }
    )