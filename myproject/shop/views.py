from django.http import HttpResponse

def home(request):
    return HttpResponse("This is Shop Home Page")
def product(request):
    return HttpResponse("This is Shop product list")

# Create your views here.
