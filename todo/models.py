from django.db import models
from datetime import datetime, date
from django.contrib.auth.models import User

# tamrin 3
class TaskManager(models.Manager):
    def overdue_tasks(self):
        today = date.today()
        return self.filter(done=False, due_date__lt=today)
#....

class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE,null=True,blank=True, related_name='tasks')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    due_date = models.DateField()          
    due_time = models.TimeField()          
    done = models.BooleanField(default=False) 

    objects = TaskManager()

    def __str__(self):
        return self.title

    
    def is_overdue(self):
        if self.done:
            return False
        if not self.due_date and not self.due_time:
            return False
        if self.due_date and self.due_time:
            dt = datetime.combine(self.due_date, self.due_time)
            return datetime.now() > dt
        if self.due_date:
            return date.today() > self.due_date
        return False

    # تمرین قبلی
    # @classmethod
    # def overdue(cls):
        # today = date.today()  
        # return cls.objects.filter(done=False, due_date__lt=today)
    def is_due_and_not_done(self):
        return (not self.done) and self.is_overdue()
#tamrin 3
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return self.user.username
