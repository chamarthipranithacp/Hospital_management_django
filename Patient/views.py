from django.shortcuts import render
from django.http import HttpResponse, JsonResponse

# -----------------------
# HTML Pages
# -----------------------

def patient(request):
    return render(request, "patient.html")


def patient_details(request):
    return render(request, "patient_details.html")


def patient_report(request):
    return render(request, "patient_report.html")


def patient_bill(request):
    return render(request, "patient_bill.html")


# -----------------------
# Dynamic URLs
# -----------------------

def patient_id(request, id):
    return HttpResponse(f"Patient ID : {id}")


def patient_name(request, name):
    return HttpResponse(f"Patient Name : {name}")


# -----------------------
# REST APIs
# -----------------------

def patient_api(request):
    return JsonResponse({
        "message": "Welcome to Patient API"
    })


def patient_details_api(request):
    return JsonResponse({
        "patient_id": "P201",
        "patient_name": "Rahul Sharma",
        "age": 28,
        "gender": "Male",
        "disease": "Viral Fever"
    })


def add_patient(request):
    if request.method == "POST":
        return JsonResponse({
            "message": "Patient Added Successfully"
        })

    return JsonResponse({"error": "POST Method Required"})


def update_patient(request):
    if request.method == "PUT":
        return JsonResponse({
            "message": "Patient Updated Successfully"
        })

    return JsonResponse({"error": "PUT Method Required"})


def delete_patient(request):
    if request.method == "DELETE":
        return JsonResponse({
            "message": "Patient Deleted Successfully"
        })

    return JsonResponse({"error": "DELETE Method Required"})
