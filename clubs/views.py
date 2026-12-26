from django.shortcuts import render, redirect, get_object_or_404
from .models import Club
from .forms import ClubForm


# Display all clubs
def club_list(request):
    clubs = Club.objects.all()
    return render(request, 'clubs/club_list.html', {
        'clubs': clubs
    })


# Add a new club
def club_create(request):
    if request.method == 'POST':
        form = ClubForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('club_list')
    else:
        form = ClubForm()

    return render(request, 'clubs/club_form.html', {
        'form': form
    })


# Edit an existing club
def club_update(request, pk):
    club = get_object_or_404(Club, pk=pk)

    if request.method == 'POST':
        form = ClubForm(request.POST, instance=club)

        if form.is_valid():
            form.save()
            return redirect('club_list')
    else:
        form = ClubForm(instance=club)

    return render(request, 'clubs/club_form.html', {
        'form': form
    })


# Delete a club
def club_delete(request, pk):
    club = get_object_or_404(Club, pk=pk)

    if request.method == 'POST':
        club.delete()
        return redirect('club_list')

    return render(request, 'clubs/club_confirm_delete.html', {
        'club': club
    })
