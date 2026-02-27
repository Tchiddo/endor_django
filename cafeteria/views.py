from django.shortcuts import render
from django.contrib.auth.decorators import login_required

def landing_page(request):
    # Static image url will be mapped here
    context = {
        'academy_image_url': '/static/cafeteria/images/academy.png'
    }
    return render(request, 'cafeteria/landing.html', context)

@login_required
def secret_menu(request):
    # Static image url will be mapped here
    context = {
        'lunch_image_url': '/static/cafeteria/images/lunch.png'
    }
    return render(request, 'cafeteria/secret_menu.html', context)
