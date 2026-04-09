from . import views
from django.urls import path

urlpatterns = [
    path("nuevo/" , views.coffe_create, name="coffee_new"),
    path("success/" , views.coffee_success, name="coffee_success"),
]