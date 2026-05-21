from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Income


@login_required
def add_income(request):

    if request.method == 'POST':

        source = request.POST.get('source')
        amount = request.POST.get('amount')
        date = request.POST.get('date')
       
        Income.objects.create(
            user=request.user,
            source=source,
            amount=amount,
            date=date
        )

        return redirect('/')

    return render(request, 'add_income.html')


@login_required
def delete_income(request, id):

    income = Income.objects.get(id=id)

    income.delete()

    return redirect('/')


@login_required
def edit_income(request, id):

    income = Income.objects.get(id=id)

    if request.method == 'POST':

        income.source = request.POST['source']
        income.amount = request.POST['amount']
        income.date = request.POST['date']

        income.save()

        return redirect('/')

    return render(
        request,
        'edit_income.html',
        {'income': income}
    )