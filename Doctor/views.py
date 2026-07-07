from django.shortcuts import render
from django.http import HttpResponse, JsonResponse

# -----------------------
# HTML Pages
# -----------------------

def doctor(request):
    return render(request, "doctor.html")


def doctor_details(request):
    return render(request, "doctor_details.html")


def doctor_profile(request):
    return render(request, "doctor_profile.html")


def doctor_contact(request):
    return render(request, "doctor_contact.html")


# -----------------------
# Dynamic URLs
# -----------------------

def doctor_id(request, id):
    return HttpResponse(f"Doctor ID : {id}")


def doctor_name(request, name):
    return HttpResponse(f"Doctor Name : {name}")


# -----------------------
# REST APIs
# -----------------------

def doctor_api(request):
    return JsonResponse({
        "message": "Welcome to Doctor API"
    })


def doctor_details_api(request):
    return JsonResponse({
        "doctor_id": "D101",
        "doctor_name": "Dr. Ramesh Kumar",
        "specialization": "Cardiologist",
        "experience": "12 Years",
        "hospital": "City Hospital"
    })


def add_doctor(request):
    if request.method == "POST":
        return JsonResponse({
            "message": "Doctor Added Successfully"
        })

    return JsonResponse({"error": "POST Method Required"})


def update_doctor(request):
    if request.method == "PUT":
        return JsonResponse({
            "message": "Doctor Updated Successfully"
        })

    return JsonResponse({"error": "PUT Method Required"})


def delete_doctor(request):
    if request.method == "DELETE":
        return JsonResponse({
            "message": "Doctor Deleted Successfully"
        })

    return JsonResponse({"error": "DELETE Method Required"})