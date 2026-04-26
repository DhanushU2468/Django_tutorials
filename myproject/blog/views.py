from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse('<h1 style="color:red">Welcome to the blog page</h1>')

def about(request):
    a=50+10
    return HttpResponse(f'About blog page :{a}')