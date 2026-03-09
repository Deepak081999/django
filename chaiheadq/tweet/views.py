from django.shortcuts import render
from .models import Tweet
from .forms import TweetForm, userRegistrationForm
from  django.shortcuts import get_object_or_404 , redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.db.models import Q

# Create your views here.
def index(request):
    return render(request, 'index.html')


def tweet_list(request):
    tweets = Tweet.objects.all().order_by('-created_at') 
    # print(tweets)    
    return render(request, 'tweet_list.html', {'tweets': tweets})

@login_required
def tweet_create(request):
    if request.method == 'POST':
        form = TweetForm(request.POST, request.FILES)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.user = request.user
            tweet.save()
            return redirect('tweet_list')
    else:
        form = TweetForm()
    return render(request, 'tweet_form.html', {'form': form})

@login_required
def tweet_edit(request, tweet_id):
    tweet = get_object_or_404(Tweet, id=tweet_id, user=request.user)
    if request.method == 'POST':
        form = TweetForm(request.POST, request.FILES, instance=tweet)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.user = request.user
            tweet.save()
        return redirect('tweet_list')
    else:
            form = TweetForm(instance=tweet)
    return render(request, 'tweet_form.html', {'form': form})
   
@login_required
def tweet_delete(request, tweet_id):
    tweet = get_object_or_404(Tweet, id=tweet_id, user=request.user)
    if request.method == 'POST':
        tweet.delete()
        return redirect('tweet_list')
    return render(request, 'tweet_delete.html', {'tweet': tweet})

def search_views(request):
    query = request.GET.get('q', '')

    if query:
        tweets = Tweet.objects.filter(
            Q(content__icontains=query) |
            Q(user__username__icontains=query)
        )
    else:
        tweets = Tweet.objects.all()

    return render(request, 'search_results/search_results.html', {
        'tweets': tweets,
        'query': query
    })

def user_registration(request):
    if request.method == 'POST':
        form = userRegistrationForm(request.POST)
        if form.is_valid():
            user =form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])        
            form.save()
            login(request, user)
            return redirect('tweet_list')
    else:
        form = userRegistrationForm()
    return render(request, 'registration/register.html', {'form': form})
    
def logout_view(request):
    logout(request)
    return redirect('tweet_list')