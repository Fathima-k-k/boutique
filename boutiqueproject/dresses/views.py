from django.shortcuts import render
from .models import Dress
from django.shortcuts import get_object_or_404,redirect


def home(request):
    return render(request, 'home.html')


def dress_list(request):
    dresses = Dress.objects.all()
    return render(request, 'view_dress.html', {'dresses': dresses})


def add_dress(request):
    if request.method == 'POST':
        dress_name = request.POST.get('dress_name')
        size = request.POST.get('size')
        colour = request.POST.get('colour')
        price = request.POST.get('price')

        Dress.objects.create(
            dress_name=dress_name,
            size=size,
            colour=colour,
            price=price
        )
        return redirect('dress_list')

    return render(request, 'add_dress.html')


def edit_dress(request, id):
    dress = get_object_or_404(Dress, id=id)

    if request.method == 'POST':
        dress.dress_name = request.POST.get('dress_name')
        dress.size = request.POST.get('size')
        dress.colour = request.POST.get('colour')
        dress.price = request.POST.get('price')
        dress.save()
        return redirect('dress_list')

    return render(request, 'edit_dress.html', {'dress': dress})


def delete_dress(request, id):
    dress = get_object_or_404(Dress, id=id)
    dress.delete()
    return redirect('dress_list')