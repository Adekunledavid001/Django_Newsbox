from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Reply, Blog, Category, Author, GeneralInfo
from .forms import ReplyForm, BlogForm, CategoryForm, AuthorForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required


# Create your views here.
# def index(request):
#     fetch 6 blogs to the index
#     blog_6 = Blog.objects.all()[:6]

#     context = {
#         "blog_6": blog_6
#     }
#     return render(request, "index.html",context)

#You should handle the sorting out one after the other


def index_page(request):

    blog_6 = Blog.objects.all().order_by('-created_at')[:6]

    context = {
        "blog_6": blog_6
    }


    return render(request,"index.html",context)


@login_required
def create_blog_page(request):
    # CREATE
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request,"Your post has been created successfully!!") #send message
            form= BlogForm()
            return redirect('home')
    else:
        form = BlogForm()

    context = {
        "form": form,
    }

    return render(request,"create_blog.html",context)



def category(request):
    return render(request,"blogpages/category.html",{})


def single_post_page(request):
    if request.method == "POST":
        form = ReplyForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"Your reply has been sent successfully!!") #send message
            form= ReplyForm()
            return redirect('single_post')
    else:
        form = ReplyForm()


        
    return render(request,"single_post.html",{"form":form})





# New Authentication
