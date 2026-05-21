from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Expense



@login_required
def add_expense(request):

    if request.method == 'POST':

        category = request.POST.get('category')
        amount = request.POST.get('amount')
        date = request.POST.get('date')

        Expense.objects.create(
            user=request.user,
            category=category,
            amount=amount,
            date=date
        )

        return redirect('/')

    return render(request, 'add_expense.html')


@login_required
def delete_expense(request, id):

    expense = Expense.objects.get(id=id)

    expense.delete()

    return redirect('/')


@login_required
def edit_expense(request, id):

    expense = Expense.objects.get(id=id)

    if request.method == 'POST':

        expense.category = request.POST.get('category')
        expense.amount = request.POST.get('amount')
        expense.date = request.POST.get('date')

        expense.save()

        return redirect('/')

    return render(
        request,
        'edit_expense.html',
        {'expense': expense}
    )

@login_required
def expense_list(request):

    expenses = Expense.objects.filter(
        user=request.user
    )

    query = request.GET.get('q')

    category = request.GET.get('category')

    if query:

        expenses = expenses.filter(

            Q(category__icontains=query)
        )

    if category:

        expenses = expenses.filter(
            category=category
        )

    return render(

        request,

        'expense_list.html',

        {

            'expenses': expenses
        }
    )