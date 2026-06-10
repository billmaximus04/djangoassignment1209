from django.urls import path
from . import views
urlpatterns = [
    path('',views.home, name='home'),
    path('houses/', views.house_list, name='house_list'),
    path('houses/1/', views.house_detail, name='house_detail'),
]