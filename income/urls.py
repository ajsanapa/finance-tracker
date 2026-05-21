from django.urls import path
from .views import (
    add_income,
    delete_income,
    edit_income
)

urlpatterns = [

    path('add/', add_income),

    path('delete/<int:id>/',
         delete_income),

    path('edit/<int:id>/',
         edit_income),

]