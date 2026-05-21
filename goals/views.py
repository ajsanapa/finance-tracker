from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import SavingsGoal


@login_required
def add_goal(request):

    if request.method == 'POST':

        goal_name = request.POST.get(
            'goal_name'
        )

        target_amount = request.POST.get(
            'target_amount'
        )

        SavingsGoal.objects.create(

            user=request.user,

            goal_name=goal_name,

            target_amount=target_amount
        )

        return redirect('/')

    return render(
        request,
        'add_goal.html'
    )