from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, Http404
from django.contrib import messages

from todo import models
from todo.forms import TaskForm


def index(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Task successfully created")
            return redirect("todo:index")
    else:
        form = TaskForm()

    tasks = models.Task.objects.order_by("-id")
    return render(request, 'tasks.html', {'tasks': tasks, 'form': form })

def detail(request, task_id):
    # try:
    #     task = models.Task.objects.get(pk=task_id)
    #     return render(request, 'detail.html', {'task': task})
    # except models.Task.DoesNotExist:
    #     raise Http404

    task = get_object_or_404(models.Task, pk=task_id)
    return render(request,'detail.html', {'task': task})


def toggle_completed(request, task_id):
    task = get_object_or_404(models.Task, pk=task_id)
    task.is_completed = request.POST.get('is_completed') == "1"
    task.save()
    return redirect("todo:index")


