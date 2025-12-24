from django.shortcuts import render
import json
from django.http import JsonResponse
from .models import CourseRegistration
from django.views.decorators.csrf import csrf_exempt

# Create your views here.
@csrf_exempt
def studentData(request):
    try:
        if request.method =="POST":
           data=json.loads(request.body)
           CourseRegistration.objects.create(
               name=data["name"],
               email=data["email"],
               course=data["course"],
               phone=data["phone"]
           )
           return JsonResponse({"status":"success","message":"Registration successful"},status=201)
        else:
            return JsonResponse({"error":"only post method is allowed"},status=400)
    except Exception as e:
        return JsonResponse({"error":"something went wrong"},status=500)
    


# Sample Input:
# {
#  "name": "Ramesh",
#  "email": "ramesh@gmail.com",
#  "course": "Python Full Stack",
#  "phone": "9876543210"
# }

# {
#  "status": "success",
#  "message": "Registration successful"}