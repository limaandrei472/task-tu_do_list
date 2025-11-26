from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('concluidas/',views.task_ok,name='task_ok'),
    path('pendentes/',views.task_nok,name='task_nok'),
]