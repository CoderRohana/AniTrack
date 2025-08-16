# tracker/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from .models import Anime
from .forms import AnimeForm

def home(request):
    if request.user.is_authenticated:
        anime_list = Anime.objects.filter(user=request.user)
        return render(request, 'tracker/home.html', {'anime_list': anime_list})
    return render(request, 'tracker/welcome.html')

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def add_anime(request):
    if request.method == 'POST':
        form = AnimeForm(request.POST)
        if form.is_valid():
            anime = form.save(commit=False)
            anime.user = request.user
            anime.save()
            messages.success(request, 'Anime added successfully!')
            return redirect('home')
    else:
        form = AnimeForm()
    return render(request, 'tracker/add_anime.html', {'form': form})

@login_required
def edit_anime(request, anime_id):
    anime = get_object_or_404(Anime, id=anime_id, user=request.user)
    if request.method == 'POST':
        form = AnimeForm(request.POST, instance=anime)
        if form.is_valid():
            form.save()
            messages.success(request, 'Anime updated successfully!')
            return redirect('home')
    else:
        form = AnimeForm(instance=anime)
    return render(request, 'tracker/edit_anime.html', {'form': form, 'anime': anime})

@login_required
def delete_anime(request, anime_id):
    anime = get_object_or_404(Anime, id=anime_id, user=request.user)
    if request.method == 'POST':
        anime.delete()
        messages.success(request, 'Anime deleted successfully!')
    return redirect('home')

@login_required
def to_watch(request):
    anime_list = Anime.objects.filter(user=request.user, status='to_watch')
    return render(request, 'tracker/to_watch.html', {'anime_list': anime_list})