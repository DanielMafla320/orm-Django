from django.shortcuts import render
from .forms import CoffeForm
from .models import Coffee


# Create your views here.
def coffe_create(request):
    if request.method == "POST" :
        form = CoffeForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "success.html")
    else:
        form = CoffeForm()
    return render(request, "coffee_form.html", {"form" : form})

def coffee_success(request):
    return render(request, "success.html")



