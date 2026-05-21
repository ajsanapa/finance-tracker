from django.db import models
from django.contrib.auth.models import User

class Expense(models.Model):
    CATEGORY_CHOICES = [

        ('Food', 'Food'),

        ('Travel', 'Travel'),

        ('Shopping', 'Shopping'),

        ('Bills', 'Bills'),

        ('Entertainment', 'Entertainment'),

        ('Others', 'Others'),

    ]


    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()
    note = models.TextField(blank=True)