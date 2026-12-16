# Uncomment the required imports before adding the code

from django.shortcuts import render
from django.http import HttpResponseRedirect, HttpResponse
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth import logout
from django.contrib import messages
from datetime import datetime

from django.http import JsonResponse
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import User
from .models import CarMake, CarModel
from django.views.decorators.csrf import csrf_exempt
import logging
import json
import requests
from .populate import initiate


# Get an instance of a logger
logger = logging.getLogger(__name__)


# Create your views here.

# Create a `login_request` view to handle sign in request
@csrf_exempt
def login_user(request):
    # Get username and password from request.POST dictionary
    data = json.loads(request.body)
    username = data['userName']
    password = data['password']
    # Try to check if provide credential can be authenticated
    user = authenticate(username=username, password=password)
    data = {"userName": username}
    if user is not None:
        # If user is valid, call login method to login current user
        login(request, user)
        data = {"userName": username, "status": "Authenticated"}
    return JsonResponse(data)

# Create a `logout_request` view to handle sign out request
# def logout_request(request):
# ...
def logout_request(request):
    username = request.user.username
    logout(request)
    return JsonResponse({
        "userName": username,
        "status": "Logged out"
    })


# Create a `registration` view to handle sign up request
# @csrf_exempt
# def registration(request):
# ...
@csrf_exempt
def registration(request):
    data = json.loads(request.body)

    username = data['userName']
    password = data['password']
    first_name = data['firstName']
    last_name = data['lastName']
    email = data['email']

    if User.objects.filter(username=username).exists():
        return JsonResponse({
            "userName": username,
            "error": "Already Registered"
        })

    user = User.objects.create_user(
        username=username,
        first_name=first_name,
        last_name=last_name,
        password=password,
        email=email
    )

    login(request, user)

    return JsonResponse({
        "userName": username,
        "status": "Authenticated"
    })
# # Update the `get_dealerships` view to render the index page with
# a list of dealerships
# def get_dealerships(request):
def get_dealerships(request, state=None):
    try:
        if state:
            response = requests.get(
                f'http://localhost:3030/fetchDealers/{state}'
            )
        else:
            response = requests.get(
                'http://localhost:3030/fetchDealers'
            )

        return JsonResponse({
            "status": response.status_code,
            "dealers": response.json()
        })

    except requests.RequestException as error:
        return JsonResponse({
            "status": 500,
            "error": str(error)
        }, status=500)
# ...
def get_dealer_details(request, dealer_id):
    try:
        response = requests.get(
            f'http://localhost:3030/fetchDealer/{dealer_id}'
        )
        return JsonResponse({
            "status": response.status_code,
            "dealer": response.json()
        })
    except requests.RequestException as error:
        return JsonResponse({"status": 500, "error": str(error)}, status=500)

# Create a `get_dealer_reviews` view to render the reviews of a dealer
# def get_dealer_reviews(request,dealer_id):
# ...
def get_dealer_reviews(request, dealer_id):
    try:
        response = requests.get(
            f'http://localhost:3030/fetchReviews/dealer/{dealer_id}'
        )
        return JsonResponse({
            "status": response.status_code,
            "reviews": response.json()
        })
    except requests.RequestException as error:
        return JsonResponse({"status": 500, "error": str(error)}, status=500)
# Create a `get_dealer_details` view to render the dealer details
# def get_dealer_details(request, dealer_id):
# ...

# Create a `add_review` view to submit a review
def get_cars(request):
    count = CarMake.objects.count()
    print(count)

    if count == 0:
        initiate()

    car_models = CarModel.objects.select_related('car_make')
    cars = []

    for car_model in car_models:
        cars.append({
            "CarModel": car_model.name,
            "CarMake": car_model.car_make.name
        })

    return JsonResponse({"CarModels": cars})


@csrf_exempt
def add_review(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            response = requests.post(
                'http://localhost:3030/insert_review',
                json=data
            )
            return JsonResponse(response.json(), status=response.status_code)
        except (requests.RequestException, json.JSONDecodeError) as error:
            return JsonResponse({"error": str(error)}, status=500)

    return JsonResponse({"error": "POST method required"}, status=405)
# ...
