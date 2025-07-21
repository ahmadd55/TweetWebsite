from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.views import LoginView, LogoutView
from .models import Tweet
from .forms import TweetForm, UserRegisterForm


def home(request):
    """Display all tweets in reverse chronological order."""
    tweets = Tweet.objects.all()
    return render(request, 'tweets/home.html', {'tweets': tweets})


def register(request):
    """User registration view."""
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Account created successfully! Welcome, {user.username}!')
            return redirect('home')
    else:
        form = UserRegisterForm()
    return render(request, 'tweets/register.html', {'form': form})


@login_required
def create_tweet(request):
    """Create a new tweet."""
    if request.method == 'POST':
        form = TweetForm(request.POST)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.author = request.user
            tweet.save()
            messages.success(request, 'Tweet posted successfully!')
            return redirect('home')
    else:
        form = TweetForm()
    return render(request, 'tweets/tweet_form.html', {'form': form, 'title': 'New Tweet'})


@login_required
def edit_tweet(request, pk):
    """Edit an existing tweet (only by owner)."""
    tweet = get_object_or_404(Tweet, pk=pk)
    
    # Check if user is the owner
    if tweet.author != request.user:
        messages.error(request, 'You can only edit your own tweets!')
        return redirect('home')
    
    if request.method == 'POST':
        form = TweetForm(request.POST, instance=tweet)
        if form.is_valid():
            form.save()
            messages.success(request, 'Tweet updated successfully!')
            return redirect('home')
    else:
        form = TweetForm(instance=tweet)
    return render(request, 'tweets/tweet_form.html', {'form': form, 'title': 'Edit Tweet'})


@login_required
def delete_tweet(request, pk):
    """Delete a tweet (only by owner)."""
    tweet = get_object_or_404(Tweet, pk=pk)
    
    # Check if user is the owner
    if tweet.author != request.user:
        messages.error(request, 'You can only delete your own tweets!')
        return redirect('home')
    
    if request.method == 'POST':
        tweet.delete()
        messages.success(request, 'Tweet deleted successfully!')
        return redirect('home')
    
    return render(request, 'tweets/tweet_confirm_delete.html', {'tweet': tweet})


class CustomLoginView(LoginView):
    template_name = 'tweets/login.html'
    
    def form_valid(self, form):
        messages.success(self.request, f'Welcome back, {form.get_user().username}!')
        return super().form_valid(form)
