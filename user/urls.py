from django.contrib import admin
from django.urls import path
from. import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index),
    path('home/',views.index),
    path('about/',views.about),
    path('gallery/',views.gallery),
    path('contact/',views.contact),
    path('team/',views.team),
    path('services/',views.services),
    path('login/',views.login),
    path('register/',views.register),
    path('logout/',views.logout),
    path('profile/',views.profile),
]