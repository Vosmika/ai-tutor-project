from django.shortcuts import render
from django.contrib.auth.models import User
from .models import Subject
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate
import json


# 🔹 REGISTER API
@csrf_exempt
def register(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            username = data.get('username')
            email = data.get('email')
            password = data.get('password')

            # Check if user already exists
            if User.objects.filter(username=username).exists():
                return JsonResponse({'error': 'Username already exists'}, status=400)

            # Create user
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password
            )

            return JsonResponse({'message': 'User registered successfully'})

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    return JsonResponse({'error': 'Invalid request'}, status=400)


# 🔹 LOGIN API
@csrf_exempt
def login(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            username = data.get('username')
            password = data.get('password')

            user = authenticate(username=username, password=password)

            if user is not None:
                return JsonResponse({'message': 'Login successful'})
            else:
                return JsonResponse({'error': 'Invalid credentials'}, status=400)

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    return JsonResponse({'error': 'Invalid request'}, status=400)
@csrf_exempt
def dashboard(request):
    if request.method == "GET":
        return JsonResponse({
            "message": "Welcome to AI Tutor Dashboard 🎓",
            "features": [
                "Select Subject",
                "Take Quiz",
                "View Progress"
            ]
        })
    
    return JsonResponse({'error': 'Invalid request'}, status=400)
@csrf_exempt
def add_subject(request):
    if request.method == "POST":
        data = json.loads(request.body)
        name = data.get('name')

        subject = Subject.objects.create(name=name)

        return JsonResponse({'message': 'Subject added successfully'})
    
    return JsonResponse({'error': 'Invalid request'}, status=400)