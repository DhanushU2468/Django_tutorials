from django.shortcuts import render
from datetime import datetime
class User:
    def __init__(self,name,age):
        self.name = name
        self.age = age
def home(request):
    context = {
        "name":"Mohit Kumar",
        "age": 25,
        "skills":["python", "django", "React"],
        "user":User("Kumar", 30),
        "blog":{
            "title": "Django Template Intro",
            "author": {
                "name": "Mohit Kumar",
            },
            "content":"<b>This is Bold</b>",
            "created_at": datetime(2025,8,18,10,30)
        },
        "empty_value": None,
    }
    return render(request,"blog/home.html",context)
def about(request):
    post ={
        "title": "My Second Templates Post",
        "descriptions": "Django is a high-level Python Web framework that encourages rapid development and clean, pragmatic design.",
        "author": "yes",
        "created_at": datetime(2025,8,19,10,30),
        "comments_count": 5,
        "tags": ["Django", "Python", "Web Development"],
        "price":100,
        "number": 7,
    }
    return render(request,"blog/about.html",{"post":post})
def blog_details(request):
    blogs =[
        {"title":"Dhango Basics","is_featured":True, "author":"Mohit Kumar"},
        {"title":"Django Advanced","is_featured":False, "author":""},
        {"title":"Django REST Framework","is_featured":False, "author":"Anu Choudhary"},
    ]
    context_1 = {
        "blogs":blogs,
        "today": datetime.now(),
        "html_code":"<b>Welcome to My Blog</b>",
    }
    return render(request,"blog/blog_details.html",context_1)