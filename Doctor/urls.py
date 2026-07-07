from django.urls import path
from . import views

urlpatterns = [

    # Templates

    path('', views.doctor),

    path('details/', views.doctor_details),

    path('profile/', views.doctor_profile),

    path('contact/', views.doctor_contact),

    # APIs

    path('api/', views.doctor_api),

    path('api/details/', views.doctor_details_api),

    path('api/add/', views.add_doctor),

    path('api/update/', views.update_doctor),

    path('api/delete/', views.delete_doctor),

    # Dynamic URLs (keep these at the end)

    path('<int:id>/', views.doctor_id),

    path('<str:name>/', views.doctor_name),

]