from django.shortcuts import render

# Create your views here.
from .models import FoodItem

def home(request):
    foods = FoodItem.objects.all()
    return render(request, 'food/home.html', {'foods': foods})