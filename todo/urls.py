from django.urls import path
from .views import TaskListView, TaskDetailView, TaskCreateView, TaskDeleteView, TaskMarkDoneView, TaskUpdateView, UsersWithoutTasksView,OverdueTaskListView
from django.views.generic import TemplateView

urlpatterns = [
    path('', TaskListView.as_view(), name='home'),
    path('<int:pk>/', TaskDetailView.as_view(), name='task_detail'),
    path('add/', TaskCreateView.as_view(), name='task_create'),
    path('<int:pk>/delete/', TaskDeleteView.as_view(), name='task_delete'),
    path('<int:pk>/edit/', TaskUpdateView.as_view(), name='task_edit'),
    path('<int:pk>/mark_done/', TaskMarkDoneView.as_view(), name='task_mark_done'),
    path('users/no-tasks/', UsersWithoutTasksView.as_view(), name='users_without_tasks'),
    path('tasks/overdue/', OverdueTaskListView.as_view(), name='overdue_tasks'),
    path('about/', TemplateView.as_view(template_name='todo/about.html'), name='about'),

]
