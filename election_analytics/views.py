from django.shortcuts import render
from django.db.models import Sum, Avg

from .models import PVCStats


def statistics(request):

    stats = PVCStats.objects.select_related("state").order_by("state__name")

    totals = stats.aggregate(
        total_registered=Sum("registered_voters"),
        total_collected=Sum("pvc_collected"),
        total_accredited=Sum("accredited_voters"),
        total_votes=Sum("votes_cast"),
        total_valid=Sum("valid_votes"),
        total_rejected=Sum("rejected_votes"),
    )

    highest_collection = max(
        stats,
        key=lambda x: x.pvc_collection_percentage,
        default=None
    )

    lowest_collection = min(
        stats,
        key=lambda x: x.pvc_collection_percentage,
        default=None
    )

    total_uncollected = (
        (totals["total_registered"] or 0)
        - (totals["total_collected"] or 0)
    )

    context = {

        "stats": stats,

        "total_registered":
            totals["total_registered"] or 0,

        "total_collected":
            totals["total_collected"] or 0,

        "total_accredited":
            totals["total_accredited"] or 0,

        "total_votes":
            totals["total_votes"] or 0,

        "total_valid":
            totals["total_valid"] or 0,

        "total_rejected":
            totals["total_rejected"] or 0,

        "highest_collection":
            highest_collection,

        "lowest_collection":
            lowest_collection,

        "total_uncollected": total_uncollected,

    }

    return render(
        request,
        "election_analytics/statistics.html",
        context
    )
