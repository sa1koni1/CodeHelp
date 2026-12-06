from django.contrib import admin
from django.urls import path, include
from tasks import views as tasks_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', tasks_views.home, name='home'),
    path('users/', include('users.urls')),
    path('tasks/', include('tasks.urls')),
]