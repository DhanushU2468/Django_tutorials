from . import views
from django.urls import path,re_path

urlpatterns=[
    path('post/<int:post_id>/',views.post_details,name="post_details"),
    path('user/<str:user_name>/',views.post_list,name="post_list"),
    path('publish/<int:year>/<int:month>/',views.article_details,name="article_details"),
    re_path(r'^article/(?P<year>[0-9]{4})/$',views.article_by_year,name="article_by_year"),
    path('year_publish/<int:year>/<int:month>/<int:day>',views.article_details_kwargs,name="article_kwargs")
]
