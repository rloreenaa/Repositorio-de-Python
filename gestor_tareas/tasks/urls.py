from django.urls import path
from . import views

urlpatterns = [
    # Listas
    path("lists/", views.list_collection),
    path("lists/<int:list_id>/", views.list_detail),

    # Tareas
    path("lists/<int:list_id>/tasks/", views.task_collection),
    path("lists/<int:list_id>/tasks/<int:task_id>/", views.task_detail),
]