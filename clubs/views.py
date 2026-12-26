from django.shortcuts import render, redirect, get_object_or_404
from .models import Club, ClubMember, Announcement
from .forms import ClubForm, ClubMemberForm, AnnouncementForm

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


# ==============================
# CLUB MEMBER MANAGEMENT
# ==============================

# Display all club members
def member_list(request):
    members = ClubMember.objects.select_related('club', 'user')

    return render(request, 'clubs/member_list.html', {
        'members': members
    })


# Add a new club member
def member_create(request):
    if request.method == 'POST':
        form = ClubMemberForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('member_list')
    else:
        form = ClubMemberForm()

    return render(request, 'clubs/member_form.html', {
        'form': form
    })


# Edit an existing club member
def member_update(request, pk):
    member = get_object_or_404(ClubMember, pk=pk)

    if request.method == 'POST':
        form = ClubMemberForm(request.POST, instance=member)

        if form.is_valid():
            form.save()
            return redirect('member_list')
    else:
        form = ClubMemberForm(instance=member)

    return render(request, 'clubs/member_form.html', {
        'form': form
    })


# Delete a club member
def member_delete(request, pk):
    member = get_object_or_404(ClubMember, pk=pk)

    if request.method == 'POST':
        member.delete()
        return redirect('member_list')

    return render(request, 'clubs/member_confirm_delete.html', {
        'member': member
    })


# ==============================
# ANNOUNCEMENT MANAGEMENT
# ==============================

# Display all announcements
def announcement_list(request):
    announcements = Announcement.objects.select_related('club')

    return render(request, 'clubs/announcement_list.html', {
        'announcements': announcements
    })


# Add a new announcement
def announcement_create(request):
    if request.method == 'POST':
        form = AnnouncementForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('announcement_list')
    else:
        form = AnnouncementForm()

    return render(request, 'clubs/announcement_form.html', {
        'form': form
    })


# Edit an announcement
def announcement_update(request, pk):
    announcement = get_object_or_404(Announcement, pk=pk)

    if request.method == 'POST':
        form = AnnouncementForm(
            request.POST, instance=announcement
        )

        if form.is_valid():
            form.save()
            return redirect('announcement_list')
    else:
        form = AnnouncementForm(instance=announcement)

    return render(request, 'clubs/announcement_form.html', {
        'form': form
    })


# Delete an announcement
def announcement_delete(request, pk):
    announcement = get_object_or_404(Announcement, pk=pk)

    if request.method == 'POST':
        announcement.delete()
        return redirect('announcement_list')

    return render(request, 'clubs/announcement_confirm_delete.html', {
        'announcement': announcement
    })
