from django.urls import path
from . import views

urlpatterns = [
    path('', views.bereken_bmi, name='bereken_bmi'),
]