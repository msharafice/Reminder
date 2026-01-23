from django.views.generic import UpdateView,ListView, DetailView , CreateView, DeleteView
from .models import Task
from django.urls import reverse_lazy
from django.contrib.auth.models import User
from django.db.models import Count
from .forms import CustomUserCreationForm
from django.shortcuts import redirect, render
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin


class TaskListView(LoginRequiredMixin, ListView):
    model = Task
    template_name = 'todo/home.html'
    context_object_name = 'tasks'
    ordering = ['due_date', 'due_time']

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user).order_by('due_date', 'due_time')


class TaskDetailView(DetailView):
    model = Task
    template_name = 'todo/task_detail.html'
    context_object_name = 'task'

class TaskCreateView(LoginRequiredMixin,CreateView):
    model = Task
    template_name = 'todo/task_create.html'
    fields = ['title', 'description', 'due_date', 'due_time']
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        form.instance.user = self.request.user
        response = super().form_valid(form)   # اول ذخیره کن
        messages.success(self.request, 'تسک با موفقیت ایجاد شد ✅')  # بعد پیام بده
        return response


class TaskDeleteView(LoginRequiredMixin,DeleteView):
    model = Task
    template_name = 'todo/task_delete.html'
    success_url = reverse_lazy('home')
    
    def post(self, request, *args, **kwargs):
        messages.success(request, 'تسک با موفقیت حذف شد ✅')
        return super().post(request, *args, **kwargs)

class TaskUpdateView(LoginRequiredMixin,UpdateView):
    model = Task
    fields = ['title', 'description', 'due_date', 'due_time', 'done']
    template_name = 'todo/task_create.html'  # همان قالب ایجاد تسک
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        messages.success(self.request, 'تسک با موفقیت ویرایش شد ✏️')
        return super().form_valid(form)


class TaskMarkDoneView(LoginRequiredMixin,UpdateView):
    model = Task
    fields = ['done']  # فقط فیلد done قابل تغییر است
    template_name = 'todo/task_mark_done.html'  # قالب جدید
    success_url = reverse_lazy('home')

    def get_initial(self):
        # وقتی ویو باز می‌شود، مقدار done را True می‌کنیم
        return {'done': True}

    def form_valid(self, form):
        form.instance.done = True  # حتماً done را True می‌کنیم
        messages.success(self.request, 'تسک انجام‌شده علامت‌گذاری شد ✅')

        return super().form_valid(form)
    
class UsersWithoutTasksView(ListView):
    model = User
    template_name = 'todo/users_without_tasks.html'
    context_object_name = 'users'

    def get_queryset(self):
        return User.objects.annotate(
            task_count=Count('tasks')
        ).filter(task_count=0)
    

class OverdueTaskListView(LoginRequiredMixin, ListView):
    model = Task
    template_name = 'todo/overdue_tasks.html'
    context_object_name = 'tasks'

    def get_queryset(self):
        return Task.objects.overdue_tasks().filter(user=self.request.user).order_by('due_date', 'due_time')



def signup_view(request):
    form = CustomUserCreationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('login')
    return render(request, 'todo/signup.html', {'form': form})
