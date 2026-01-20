from django import forms
from spotify_app.models import Track, Artist

class TrackForm(forms.ModelForm):
    artists = forms.ModelMultipleChoiceField(
        queryset=Artist.objects.all(),
        widget=forms.SelectMultiple(attrs={
            'class': 'form-select',
            'size': 8
        })
    )

    class Meta:
        model = Track
        fields = '__all__'
