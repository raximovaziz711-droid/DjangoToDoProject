from django.urls import path
from apps.views import todo_list, todo_add

urlpatterns = [
    path('', todo_list),
    path('todo-list/', todo_list, name='todo-list'),
    path('add/', todo_add, name='todo-add')
]