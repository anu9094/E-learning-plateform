from django.contrib import admin
from django.urls import path
from . import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('dashboard/',views.dashboard),
    path('category/',views.mycategory),
    path('lecturecat/',views.lecturecat),
    path('lectures/',views.lectures),
    path('enotes/',views.enotes),
    path('profile/',views.profile),
    path('logout/',views.logout),
    path('softwarekit/',views.software),
    path('task/',views.task),
    path('tsubmitted/',views.tsubmitted),

]