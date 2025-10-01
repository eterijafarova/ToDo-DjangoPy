from django.urls import path
from . import views

app_name ='todo'
urlpatterns = [
    path('', views.index, name='index'),


    path('<int:task_id>', views.detail, name='detail'),
    path('<int:task_id>/completed', views.toggle_completed, name='toggle_completed'),
]