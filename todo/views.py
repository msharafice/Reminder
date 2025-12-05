from django.views.generic import UpdateView,ListView, DetailView , CreateView, DeleteView
from .models import Task
from django.urls import reverse_lazy


class TaskListView(ListView):
    model = Task
    template_name = 'todo/home.html'
    context_object_name = 'tasks'
    ordering = ['due_date', 'due_time']


class TaskDetailView(DetailView):
    model = Task
    template_name = 'todo/task_detail.html'
    context_object_name = 'task'

class TaskCreateView(CreateView):
    model = Task
    template_name = 'todo/task_create.html'
    fields = ['title', 'description', 'due_date', 'due_time']
    success_url = reverse_lazy('home')


class TaskDeleteView(DeleteView):
    model = Task
    template_name = 'todo/task_delete.html'
    success_url = reverse_lazy('home')
class TaskUpdateView(UpdateView):
    model = Task
    fields = ['title', 'description', 'due_date', 'due_time', 'done']
    template_name = 'todo/task_create.html'  # همان قالب ایجاد تسک
    success_url = reverse_lazy('home')


class TaskMarkDoneView(UpdateView):
    model = Task
    fields = ['done']  # فقط فیلد done قابل تغییر است
    template_name = 'todo/task_mark_done.html'  # قالب جدید
    success_url = reverse_lazy('home')

    def get_initial(self):
        # وقتی ویو باز می‌شود، مقدار done را True می‌کنیم
        return {'done': True}

    def form_valid(self, form):
        form.instance.done = True  # حتماً done را True می‌کنیم
        return super().form_valid(form)
    
