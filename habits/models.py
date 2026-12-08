from django.db import models

from django.contrib.auth.models import User

class Habit(models.Model):
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    name=models.CharField(max_length=200)
    goal_minutes=models.IntegerField(default=30)
    created_at=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name

class HabitLog(models.Model):
    habit=models.ForeignKey(Habit,on_delete=models.CASCADE)
    date=models.DateField()
    done=models.BooleanField(default=False)

    def __str__(self):
        return f"{self.habit.name}-{self.date}"
