from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Budget


@login_required
def add_budget(request):

    if request.method == 'POST':

        amount = request.POST['amount']
        month = request.POST['month']
        year = request.POST['year']

        Budget.objects.create(

            user=request.user,
            amount=amount,
            month=month,
            year=year
        )

        return redirect('dashboard')

    return render(
        request,
        'add_budget.html'
    )