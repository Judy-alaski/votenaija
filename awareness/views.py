from django.shortcuts import render

def campaign(request):
    return render(request, 'awareness/campaign.html')
