from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('concluidas/',views.task_ok,name='task_ok'),
    path('pendentes/',views.task_nok,name='task_nok'),
    path('create/', views.task_create, name='task_create'),
    path('update/<int:pk>/', views.task_update, name='task_update'), # Nova url para editar
    path('delete/<int:pk>/', views.task_delete, name='task_delete'), # Nova url para deletar
]