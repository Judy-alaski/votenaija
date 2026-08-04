from django.shortcuts import render
from locations.models import State, LGA, PollingUnit, Ward
from election_analytics.models import PVCStats

def home(request):

    context = {
        "states_count": State.objects.count(),
        "lgas_count": LGA.objects.count(),
        "wards_count": Ward.objects.count(),
        "polling_units_count": PollingUnit.objects.count(),
        "stats": PVCStats.objects.select_related("state").order_by("-pvc_collected")[:6],
    }

    return render(
        request,
        'core/home.html',
        context
    )
