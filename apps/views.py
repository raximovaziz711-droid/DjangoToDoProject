from django.shortcuts import render

def todo_list(request):
    """Todo ro'yxati pagesini ko'rsatish"""
    return render(request, 'todo-list.html')

def todo_add(request):
    """Yangi todo qo'shish pagesini ko'rsatish"""
    return render(request, 'todo-add.html')