from django.urls import path
from . import views

urlpatterns = [

    # HTML Pages

    path('', views.patient),

    path('details/', views.patient_details),

    path('report/', views.patient_report),

    path('bill/', views.patient_bill),

    # REST APIs

    path('api/', views.patient_api),

    path('api/details/', views.patient_details_api),

    path('api/add/', views.add_patient),

    path('api/update/', views.update_patient),

    path('api/delete/', views.delete_patient),

    # Dynamic URLs (keep at the end)

    path('<int:id>/', views.patient_id),

    path('<str:name>/', views.patient_name),

]