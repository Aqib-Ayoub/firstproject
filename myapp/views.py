from django.shortcuts import render
from django.http import HttpResponse as HTTPResponse

def hello_world(request):
    return HTTPResponse('Hello, World!')

# Create your views here.
 