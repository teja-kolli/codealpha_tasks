from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),

    path('post/<int:id>/', views.post_detail, name='post_detail'),
    path('delete_post/<int:id>/', views.delete_post, name='delete_post'),

    path('add_comment/<int:id>/', views.add_comment, name='add_comment'),
    path('delete_comment/<int:id>/', views.delete_comment, name='delete_comment'),

    path('like/<int:id>/', views.like_post, name='like_post'),
    path('unlike/<int:id>/', views.unlike_post, name='unlike_post'),

    path('follow/<str:username>/', views.follow_user, name='follow_user'),
    path('unfollow/<str:username>/', views.unfollow_user, name='unfollow_user'),
    path('profile/<str:username>/', views.profile, name='profile'),
]