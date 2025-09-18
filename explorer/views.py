from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Article, Comment, Profile
from .forms import ContactForm, CommentForm, ProfileForm

def index(request):
    comments = Comment.objects.filter(page="Homepage").order_by("-timestamp")
    if request.method == "POST" and request.user.is_authenticated:
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.page = "Homepage"
            comment.save()
            return redirect('home')
    else:
        form = CommentForm()
    return render(request, "explorer/index.html", {
        "form": form,
        "comments": comments
    })

def culture_view(request):
    comments = Comment.objects.filter(page="Culture").order_by("-timestamp")
    if request.method == "POST" and request.user.is_authenticated:
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.page = "Culture"
            comment.save()
            return redirect('culture')
    else:
        form = CommentForm()
    return render(request, "explorer/culture.html", {
        "form": form,
        "comments": comments
    })

def nature_view(request):
    comments = Comment.objects.filter(page="Nature").order_by("-timestamp")
    if request.method == "POST" and request.user.is_authenticated:
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.page = "Nature"
            comment.save()
            return redirect('nature')
    else:
        form = CommentForm()
    return render(request, "explorer/nature.html", {
        "form": form,
        "comments": comments
    })

def people_view(request):
    comments = Comment.objects.filter(page="People").order_by("-timestamp")
    if request.method == "POST" and request.user.is_authenticated:
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.page = "People"
            comment.save()
            return redirect('people')
    else:
        form = CommentForm()
    return render(request, "explorer/people.html", {
        "form": form,
        "comments": comments
    })

def language_view(request):
    comments = Comment.objects.filter(page="Language").order_by("-timestamp")
    if request.method == "POST" and request.user.is_authenticated:
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.page = "Language"
            comment.save()
            return redirect('language')
    else:
        form = CommentForm()
    return render(request, "explorer/language.html", {
        "form": form,
        "comments": comments
    })

def foods_view(request):
    comments = Comment.objects.filter(page="Foods").order_by("-timestamp")
    if request.method == "POST" and request.user.is_authenticated:
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.page = "Foods"
            comment.save()
            return redirect('foods')
    else:
        form = CommentForm()
    return render(request, "explorer/foods.html", {
        "form": form,
        "comments": comments
    })

def sport_view(request):
    comments = Comment.objects.filter(page="Sport").order_by("-timestamp")
    if request.method == "POST" and request.user.is_authenticated:
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.page = "Sport"
            comment.save()
            return redirect('sport')
    else:
        form = CommentForm()
    return render(request, "explorer/sport.html", {
        "form": form,
        "comments": comments
    })

def fashion_view(request):
    comments = Comment.objects.filter(page="Fashion").order_by("-timestamp")
    if request.method == "POST" and request.user.is_authenticated:
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.page = "Fashion"
            comment.save()
            return redirect('fashion')
    else:
        form = CommentForm()
    return render(request, "explorer/fashion.html", {
        "form": form,
        "comments": comments
    })

def article_detail(request, id):
    article = get_object_or_404(Article, pk=id)
    return render(request, "explorer/article_detail.html", {"article": article})

def contact_view(request):
    success = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            success = True
            form = ContactForm()
    else:
        form = ContactForm()
    return render(request, "explorer/contact.html", {"form": form, "success": success})

def projects(request):
    comments = Comment.objects.filter(page="Projects").order_by("-timestamp")
    if request.method == "POST" and request.user.is_authenticated:
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.page = "Projects"
            comment.save()
            return redirect('projects')
    else:
        form = CommentForm()
    return render(request, "explorer/projects.html", {
        "form": form,
        "comments": comments
    })

@login_required
def profile_view(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile)  
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfileForm(instance=profile)

    comment_count = Comment.objects.filter(user=request.user).count()

    return render(request, "explorer/profile.html", {
        "form": form,
        "comment_count": comment_count,
        "profile": profile  
    })


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("profile")
    else:
        form = UserCreationForm()
    return render(request, "accounts/register.html", {"form": form})
