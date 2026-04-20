from django.shortcuts import render
from django.http import JsonResponse
from .models import Tax_Zeeslak, Bio_Zeeslak
from .inladen_db import inladen_tax, inladen_bio

def zeeslak_locations(request):
    tax_records = Tax_Zeeslak.objects.select_related("link_bio")
    results = []
    for tax in tax_records:
        results.extend(tax.to_location_dicts())

    return JsonResponse(results, safe=False)

def home(request):
    if not Bio_Zeeslak.objects.exists():
        inladen_bio()
    if not Tax_Zeeslak.objects.exists():
        inladen_tax()
    return render(request, 'home.html')

def over(request):
    return render(request, 'over.html')

def map(request):
    return render(request, 'map.html')

def datasets(request):
    bio_data = Bio_Zeeslak.objects.all()
    tax_data = Tax_Zeeslak.objects.select_related("link_bio").all()
    data = {
        "bio_data": bio_data,
        "tax_data": tax_data
    }
    return render(request, 'datasets.html', data)