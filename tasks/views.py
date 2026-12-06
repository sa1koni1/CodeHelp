from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import render, redirect, get_object_or_404

from .forms import TaskForm, AnswerForm
from .models import Task, Answer


def home(request):
    return render(request, 'home.html')


def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'tasks/task_list.html', {'tasks': tasks})


@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.author = request.user
            task.save()
            return redirect('task_detail', pk=task.pk)
    else:
        form = TaskForm()
    return render(request, 'tasks/task_form.html', {'form': form})


def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk)
    answers = task.answers.all()

    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect('login')
        form = AnswerForm(request.POST)
        if form.is_valid():
            answer = form.save(commit=False)
            answer.task = task
            answer.author = request.user
            answer.save()
            return redirect('task_detail', pk=task.pk)
    else:
        form = AnswerForm()

    context = {'task': task, 'answers': answers, 'form': form}
    return render(request, 'tasks/task_detail.html', context)


@login_required
def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if task.author != request.user:
        raise PermissionDenied
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_detail', pk=task.pk)
    else:
        form = TaskForm(instance=task)
    return render(request, 'tasks/task_form.html', {'form': form, 'is_edit': True})


@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if task.author != request.user:
        raise PermissionDenied
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request, 'tasks/task_delete.html', {'task': task})


@login_required
def answer_delete(request, pk):
    answer = get_object_or_404(Answer, pk=pk)
    if answer.author != request.user:
        raise PermissionDenied
    task_pk = answer.task.pk
    if request.method == 'POST':
        answer.delete()
    return redirect('task_detail', pk=task_pk)


@login_required
def answer_best(request, pk):
    answer = get_object_or_404(Answer, pk=pk)
    task = answer.task
    if task.author != request.user:
        raise PermissionDenied
    if request.method == 'POST':
        if task.best_answer_id == answer.pk:
            task.best_answer = None
        else:
            task.best_answer = answer
        task.save()
    return redirect('task_detail', pk=task.pk)