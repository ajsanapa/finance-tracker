from django.db import models
from django.contrib.auth.models import User


class SavingsGoal(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    goal_name = models.CharField(
        max_length=100
    )

    target_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    created_at = models.DateField(
        auto_now_add=True
    )

    def __str__(self):

        return self.goal_name