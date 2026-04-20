from django.contrib import admin
from django.urls import path
from FifthApp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home),
    path('home.html', views.home),
    path('over.html', views.over),
    path('map.html', views.map),
    path('datasets.html', views.datasets),
    path("api/zeeslakken/", views.zeeslak_locations, name="zeeslak_locations"),
]
