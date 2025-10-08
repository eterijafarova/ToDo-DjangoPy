from django.urls import path, include
from api.models import CategoryResource, TaskResource  # ресурсы из api/api.py

category_resource = CategoryResource()
task_resource = TaskResource()

urlpatterns = [
    path('category/', include(category_resource.urls)),
    path('task/', include(task_resource.urls)),
    path('api/v1/tasks/', include('todo.urls')),
]
