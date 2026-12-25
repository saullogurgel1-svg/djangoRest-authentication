from rest_framework.response import Response
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view
from .models import User
from rest_framework import status
from django.db import IntegrityError

# Create your views here.

@api_view(["POST"])
def login(request):
    email = request.data.get("email")
    password = request.data.get("password")

    user = authenticate(request, username = email, password = password)

    if user is not None:
        print(user.id)
        return Response({"auth" : True, "id" : user.id})
    return Response({"auth":False, "id" : -1})

@api_view(["POST"])
def register(request):
    username = request.data.get("username")
    email = request.data.get("email")
    password = request.data.get("password")

    user = User(email = email, username = username)
    user.set_password(password)
    try:
        user.save()
    except IntegrityError:
        return Response({"auth" : False, "id" : -1})
    return Response({"auth": True, "id" : user.id})
