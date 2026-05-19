from django.shortcuts import render, get_object_or_404, redirect
from . import models
from . import forms
from django.contrib.auth import login
from django.contrib.auth.views import LoginView, LogoutView
from django.views import generic
from django.urls import reverse
from django.db.models import Q
from django.contrib.auth.mixins import LoginRequiredMixin


#register
class RegisterView(generic.FormView):
    template_name = 'CineBoard/register.html'
    form_class = forms.RegisterForm

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse('movie_list')
    

#login
class CustomLoginView(LoginView):
    template_name = 'CineBoard/login.html'
    authentication_form = forms.LoginForm

    def get_success_url(self):
        return reverse('movie_list')


#logout
class CustomLogoutView(LogoutView):
    def get_next_page(self):
        return reverse('movie_list')


#movies list
class MovieListView(generic.ListView):
    template_name = 'CineBoard/movie_list.html'
    context_object_name = 'movies'
    model = models.Movie
    paginate_by = 9

    def get_queryset(self):
        qs = self.model.objects.all()
        q = self.request.GET.get('q', '')
        genre_pk = self.request.GET.get('genre', '')
        if q:
            qs = qs.filter(Q(title__icontains=q) | Q(director__icontains=q))
        if genre_pk:
            qs = qs.filter(genres__pk=genre_pk)
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['genres'] = models.Genre.objects.all()
        context['search_form'] = forms.SearchForm(self.request.GET or None)
        context['current_genre'] = self.request.GET.get('genre', '')
        context['current_q'] = self.request.GET.get('q', '')
        return context
    

#movies details 

class MovieDetailView(generic.DetailView):
    template_name = 'CineBoard/movie_detail.html'
    context_object_name = 'movie'
    model = models.Movie

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comments'] = self.object.comments.all()
        context['comment_form'] = forms.CommentForm()
        return context
    


#create movie
class MovieCreateView(LoginRequiredMixin, generic.CreateView):
    template_name = 'CineBoard/movie_form.html'
    model = models.Movie
    form_class = forms.MovieForm

    def form_valid(self, form):
        form.instance.added_by = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('movie_list')
    

#update movie
class MovieUpdateView(LoginRequiredMixin, generic.UpdateView):
    template_name = 'CineBoard/movie_form.html'
    model = models.Movie
    form_class = forms.MovieForm

    def get_success_url(self):
        return reverse('movie_detail', kwargs={'pk': self.object.pk})


#delete movie
class MovieDeleteView(LoginRequiredMixin, generic.DeleteView):
    template_name = 'CineBoard/movie_confirm_delete.html'
    model = models.Movie

    def get_success_url(self):
        return reverse('movie_list')
    

#genres list
class GenreMovieListView(generic.ListView):
    template_name = 'CineBoard/movie_list.html'
    context_object_name = 'movies'
    model = models.Movie
    paginate_by = 9

    def get_queryset(self):
        self.genre = get_object_or_404(models.Genre, pk=self.kwargs['pk'])
        return self.model.objects.filter(genres=self.genre)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['genres'] = models.Genre.objects.all()
        context['current_genre'] = self.genre.pk
        context['search_form'] = forms.SearchForm()
        return context


#comment create
class CommentCreateView(LoginRequiredMixin, generic.CreateView):
    model = models.Comment
    form_class = forms.CommentForm

    def form_valid(self, form):
        form.instance.movie = get_object_or_404(models.Movie, pk=self.kwargs['pk'])
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('movie_detail', kwargs={'pk': self.kwargs['pk']})
    

#comment delete
class CommentDeleteView(LoginRequiredMixin, generic.DeleteView):
    template_name = 'CineBoard/comment_confirm_delete.html'
    model = models.Comment

    def get_success_url(self):
        return reverse('movie_detail', kwargs={'pk': self.object.movie.pk})


#vip book
class VIPBookView(LoginRequiredMixin, generic.CreateView):
    template_name = 'CineBoard/vip_book.html'
    model = models.VIPSeat
    form_class = forms.VIPSeatForm

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('movie_detail', kwargs={'pk': self.object.movie.pk})


#vip cancel
class VIPCancelView(LoginRequiredMixin, generic.DeleteView):
    template_name = 'CineBoard/vip_cancel.html'
    model = models.VIPSeat

    def get_object(self, queryset=None):
        return get_object_or_404(models.VIPSeat, user=self.request.user)

    def get_success_url(self):
        return reverse('movie_detail', kwargs={'pk': self.object.movie.pk})