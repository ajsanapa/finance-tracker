from django.urls import path
from .views import expense_list
from .views import (
    add_expense,
    delete_expense,
    edit_expense
)

urlpatterns = [

    path(
        'add/',
        add_expense,
        name='add_expense'
    ),

    path(
        'list/',
        expense_list,
        name='expense_list'
    ),

    path('delete/<int:id>/',
         delete_expense),

    path('edit/<int:id>/',
         edit_expense),

         

]