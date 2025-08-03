from django.shortcuts import render
from django.http import HttpResponse as HTTPResponse

def hello_world(request):
    return HTTPResponse('Hello, World!'),

# Create your views here.
def home(request):
    return render(request, 'index.html', {'message': 'Welcome to the Home Page!'})