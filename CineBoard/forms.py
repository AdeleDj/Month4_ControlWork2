from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .models import Movie, Comment, VIPSeat


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, initial='@gmail.com')

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')


class LoginForm(AuthenticationForm):
    pass


class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['title', 'description', 'photo', 'release_year',
                  'director', 'country', 'duration', 
                  'language', 'rating', 'genres']
        

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']


class VIPSeatForm(forms.ModelForm):
    class Meta:
        model = VIPSeat
        fields = ['seat_number', 'movie']


class SearchForm(forms.Form):
    q = forms.CharField(label='', max_length=100)