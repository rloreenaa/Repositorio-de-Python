from django.db import models

class TaskList(models.Model):
    name = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Task(models.Model):
    title = models.CharField(max_length=200)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    # Relación: Una tarea pertenece a una lista
    task_list = models.ForeignKey(TaskList, on_delete=models.CASCADE, related_name="tasks")

    def __str__(self):
        return self.title