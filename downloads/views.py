
from django.shortcuts import render


def downloads(request):
    return render(request, 'downloads/downloads.html')
