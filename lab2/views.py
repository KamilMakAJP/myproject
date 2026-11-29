from django.shortcuts import render, get_object_or_404
from .models import Photo

def home(request):
    context = {
        "hobby_name": "Fotografia",
        "description": "Uwielbiam uwieczniać ulotne chwile za pomocą aparatu."
    }
    return render(request, 'lab2/home.html', context)

def about(request):
    return render(request, 'lab2/about.html')

def gallery(request):
    return render(request, 'lab2/gallery.html')


def gallery(request):
    photos = Photo.objects.all().order_by('-date_taken')
    total_photos = photos.count()
    
    context = {
        'photos': photos,
        'total_photos': total_photos,
    }
    return render(request, 'lab2/gallery.html', context)

def photo_detail(request, photo_id):
    photo = get_object_or_404(Photo, id=photo_id)
    return render(request, 'lab2/photo_detail.html', {'photo': photo})

def gallery(request):
    only_fav = request.GET.get('fav') == '1'
    if only_fav:
        photos = Photo.objects.filter(is_favorite=True).order_by('-date_taken')
    else:
        photos = Photo.objects.all().order_by('-date_taken')

    context = {
        'photos': photos,
        'total_photos': photos.count(),
        'only_fav': only_fav,
    }
    return render(request, 'lab2/gallery.html', context)