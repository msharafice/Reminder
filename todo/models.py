from django.db import models
from datetime import datetime, date

class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    due_date = models.DateField()          
    due_time = models.TimeField()          
    done = models.BooleanField(default=False) 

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

    
    @classmethod
    def overdue(cls):
        today = date.today()  
        return cls.objects.filter(done=False, due_date__lt=today)
    def is_due_and_not_done(self):
        return (not self.done) and self.is_overdue()

