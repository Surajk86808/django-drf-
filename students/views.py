from http.client import HTTPResponse
from django.shortcuts import render 


# Create your views here.
def students(request):
    return HTTPResponse("This is the students page")  # Assuming you want a simple response