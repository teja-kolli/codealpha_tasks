from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Post, Comment, Follow

@login_required
def home(request):
    if request.method == 'POST':
        content = request.POST.get('content')
        image = request.FILES.get('image')

        Post.objects.create(
            author=request.user,
            content=content,
            image=image
        )
        return redirect('home')
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'home.html', {'posts': posts})

def post_detail(request, id):
    post = get_object_or_404(Post, id=id)
    return render(request, 'post_detail.html', {'post': post})

def register(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        return redirect('home')
    return render(request, 'register.html')

def login_user(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
    return render(request, 'login.html')

def logout_user(request):
    logout(request)
    return redirect('login')

@login_required
def post_detail(request, id):
    post = get_object_or_404(Post, id=id)
    return render(request, 'post_detail.html', {'post': post})

@login_required
def delete_post(request, id):
    post = get_object_or_404(Post, id=id)
    if post.author == request.user:
        post.delete()
    return redirect('home')

@login_required
def add_comment(request, id):
    post = get_object_or_404(Post, id=id)
    if request.method == "POST":
        text = request.POST.get('text')
        Comment.objects.create(post=post, user=request.user, text=text)
    return redirect('post_detail', id=id)

@login_required
def delete_comment(request, id):
    comment = get_object_or_404(Comment, id=id)
    post_id = comment.post.id
    if comment.user == request.user:
        comment.delete()
    return redirect('post_detail', id=post_id)

@login_required
def like_post(request, id):
    post = get_object_or_404(Post, id=id)
    post.likes.add(request.user)
    return redirect('home')

@login_required
def unlike_post(request, id):
    post = get_object_or_404(Post, id=id)
    post.likes.remove(request.user)
    return redirect('home')

@login_required
def follow_user(request, username):
    user_to_follow = get_object_or_404(User, username=username)
    Follow.objects.get_or_create(follower=request.user, following=user_to_follow)
    return redirect('profile', username=username)

@login_required
def unfollow_user(request, username):
    user_to_unfollow = get_object_or_404(User, username=username)
    Follow.objects.filter(follower=request.user, following=user_to_unfollow).delete()
    return redirect('profile', username=username)

@login_required
def profile(request, username):
    user_profile = get_object_or_404(User, username=username)
    posts = Post.objects.filter(author=user_profile).order_by('-created_at')

    followers_count = Follow.objects.filter(following=user_profile).count()
    following_count = Follow.objects.filter(follower=user_profile).count()

    is_following = False
    if request.user != user_profile:
        is_following = Follow.objects.filter(
            follower=request.user,
            following=user_profile
        ).exists()

    context = {
        'user_profile': user_profile,
        'posts': posts,
        'followers_count': followers_count,
        'following_count': following_count,
        'is_following': is_following
    }

    return render(request, 'profile.html', context)
