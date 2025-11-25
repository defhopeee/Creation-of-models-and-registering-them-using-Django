from django.shortcuts import render, redirect
from jumia_app.models import *

def index(request):
    if request.method == "POST":
        # Get data from the form
        name = request.POST.get("name")
        model = request.POST.get("model")
        color = request.POST.get("color")
        price = request.POST.get("price")
        quantity = request.POST.get("quantity")

        # Save to database
        Phone.objects.create(
            name=name,
            model=model,
            color=color,
            price=price,
            quantity=quantity
        )

        # Redirect to avoid duplicate submissions on refresh
        return redirect("index")

    # If GET request → just show the form
    return render(request, "index.html")
