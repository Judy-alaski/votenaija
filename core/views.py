from django.shortcuts import render

from locations.models import (
    State,
    LGA,
    Ward,
    PollingUnit,
)

from elections.models import (
    Election,
    Candidate,
    PoliticalParty,
)


def get_platform_statistics():
    """
    Returns platform statistics for the homepage
    and future dashboards.
    """

    return {

        "state_count": State.objects.count(),

        "lga_count": LGA.objects.count(),

        "ward_count": Ward.objects.count(),

        "polling_unit_count": PollingUnit.objects.count(),

        "election_count": Election.objects.count(),

        "candidate_count": Candidate.objects.count(),

        "party_count": PoliticalParty.objects.count(),

    }


def home(request):

    context = {

        "page_title": "VoteNaija",

        **get_platform_statistics(),

    }

    return render(
        request,
        "core/home.html",
        context,
    )


def about(request):

    return render(
        request,
        "core/about.html",
    )


def contact(request):

    return render(
        request,
        "core/contact.html",
    )