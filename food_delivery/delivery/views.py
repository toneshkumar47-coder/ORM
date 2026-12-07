from django.shortcuts import render
from .models import FoodItems

def home(request):
    foods = FoodItems.objects.all()
    return render(request, 'home.html', {'foods': foods})