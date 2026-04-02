from django.shortcuts import render, redirect, get_object_or_404
from .models import VolleyPlayer
from .forms import VolleyPlayerForm

def player_list(request):
    players = VolleyPlayer.objects.all()
    return render(request, 'players/player_list.html', {'players': players})

def player_create(request):
    if request.method == 'POST':
        form = VolleyPlayerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('player_list')
    else:
        form = VolleyPlayerForm()
    return render(request, 'players/player_form.html', {'form': form, 'title': 'Add Player'})

def player_update(request, pk):
    player = get_object_or_404(VolleyPlayer, pk=pk)
    if request.method == 'POST':
        form = VolleyPlayerForm(request.POST, instance=player)
        if form.is_valid():
            form.save()
            return redirect('player_list')
    else:
        form = VolleyPlayerForm(instance=player)
    return render(request, 'players/player_form.html', {'form': form, 'title': 'Update Player'})

def player_delete(request, pk):
    player = get_object_or_404(VolleyPlayer, pk=pk)
    if request.method == 'POST':
        player.delete()
        return redirect('player_list')
    return render(request, 'players/player_confirm_delete.html', {'player': player})