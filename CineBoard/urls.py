from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.RegisterView.as_view(), name='register'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.CustomLogoutView.as_view(), name='logout'),
    path('', views.MovieListView.as_view(), name='movie_list'),
    path('movie/add/', views.MovieCreateView.as_view(), name='movie_create'),
    path('movie/<int:pk>/', views.MovieDetailView.as_view(), name='movie_detail'),
    path('movie/<int:pk>/edit/', views.MovieUpdateView.as_view(), name='movie_update'),
    path('movie/<int:pk>/delete/', views.MovieDeleteView.as_view(), name='movie_delete'),
    path('genre/<int:pk>/', views.GenreMovieListView.as_view(), name='genre_movies'),
    path('movie/<int:pk>/comment/', views.CommentCreateView.as_view(), name='comment_create'),
    path('comment/<int:pk>/delete/', views.CommentDeleteView.as_view(), name='comment_delete'),
    path('movie/<int:pk>/vip/book/', views.VIPBookView.as_view(),  name='vip_book'),
    path('vip/cancel/', views.VIPCancelView.as_view(), name='vip_cancel'),
]