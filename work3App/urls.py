from django.urls import path
from . import views

urlpatterns = [
    path("",views.index_page,name="home"),
    path("category/",views.category,name="_category"),
    path("single_post/",views.single_post_page,name="single_post"),
    path("create_blog/",views.create_blog_page,name="create_blog"),
]