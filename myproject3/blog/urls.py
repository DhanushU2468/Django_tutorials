from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('blog/about',views.about,name='about'),
    path('blog/blog_details',views.blog_details,name='blog_details')
]