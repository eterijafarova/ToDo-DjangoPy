from django.contrib import admin
from django.urls import path, include
from tastypie.api import Api
from api.models import CategoryResource, TaskResource

# создаём API и регистрируем ресурсы
api = Api(api_name='v1')
api.register(CategoryResource())
api.register(TaskResource())

urlpatterns = [
    path('admin/', admin.site.urls),
    path('todo/', include('todo.urls')),

    # Подключаем все ресурсы Tastypie через один include
    path('api/', include(api.urls)),
]
