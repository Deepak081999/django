from django.urls import path
from .import views

urlpatterns = [
    # path('', views.index, name='index'),
    path('', views.tweet_list, name='tweet_list'),
    path('create/', views.tweet_create, name='tweet_create'),
    path('<int:tweet_id>/edit/', views.tweet_edit, name='tweet_edit'),
    path('<int:tweet_id>/delete/', views.tweet_delete, name='tweet_delete'),
    path('register/', views.user_registration, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('search_results/', views.search_views, name='search_results'),
    
    
] 