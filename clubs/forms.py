from django import forms
from .models import Club, ClubMember, Announcement


class ClubForm(forms.ModelForm):
    class Meta:
        model = Club
        fields = ['name', 'description']

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter club name'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter club description',
                'rows': 4
            }),
        }


class ClubMemberForm(forms.ModelForm):
    class Meta:
        model = ClubMember
        fields = ['club', 'user', 'position']


class AnnouncementForm(forms.ModelForm):
    class Meta:
        model = Announcement
        fields = ['club', 'title', 'body', 'published_at']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter announcement title'
            }),
            'body': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter announcement content',
                'rows': 5
            }),
            'published_at': forms.DateTimeInput(attrs={
                'type': 'datetime-local',
                'class': 'form-control'
            }),
        }
