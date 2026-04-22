from django.shortcuts import render

def todo_list(request):
    """Todo ro'yxati sahifasini ko'rsatish"""
    return render(request, 'todo-list.html')

def todo_add(request):
    """Yangi todo qo'shish sahifasini ko'rsatish"""
    return render(request, 'todo-add.html')