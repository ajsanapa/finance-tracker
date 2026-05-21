from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from income.models import Income
from expenses.models import Expense
from budget.models import Budget

from django.db.models import Sum
from django.db.models.functions import ExtractMonth

from django.http import HttpResponse
from reportlab.pdfgen import canvas

from goals.models import SavingsGoal

import openpyxl
from django.http import HttpResponse

import numpy as np

from groq import Groq

import os

client = Groq(
   api_key="YOUR_API_KEY"
)

@login_required
def dashboard(request):

    incomes = Income.objects.filter(
        user=request.user
    )

    expenses = Expense.objects.filter(
        user=request.user
    )

    total_income = incomes.aggregate(
        Sum('amount')
    )['amount__sum'] or 0

    total_expense = expenses.aggregate(
        Sum('amount')
    )['amount__sum'] or 0

    balance = total_income - total_expense

    budget = Budget.objects.filter(
        user=request.user
    ).last()

    warning = None

    remaining_budget = None

    if budget:

        remaining_budget = (
            budget.amount - total_expense
        )

        if total_expense > budget.amount:

            warning = (
                "⚠ You exceeded your budget!"
            )

        else:

            warning = (
                f"₹ {remaining_budget} remaining in budget"
            )

    food_total = expenses.filter(
        category='Food'
    ).aggregate(
        Sum('amount')
    )['amount__sum'] or 0

    travel_total = expenses.filter(
        category='Travel'
    ).aggregate(
        Sum('amount')
    )['amount__sum'] or 0

    shopping_total = expenses.filter(
        category='Shopping'
    ).aggregate(
        Sum('amount')
    )['amount__sum'] or 0

    bills_total = expenses.filter(
        category='Bills'
    ).aggregate(
        Sum('amount')
    )['amount__sum'] or 0

    entertainment_total = expenses.filter(
        category='Entertainment'
    ).aggregate(
        Sum('amount')
    )['amount__sum'] or 0


    ai_message = ""

    if total_expense > total_income:

        ai_message = (
            "⚠ Your expenses are higher than income."
        )

    elif food_total > 5000:

        ai_message = (
            "🍔 Food spending is very high."
        )

    elif travel_total > 5000:

        ai_message = (
           "✈ Travel expenses increased this month."
        )

    elif balance > 10000:

        ai_message = (
           "💰 Great savings this month!"
        )

    else:

        ai_message = (
           "✅ Your financial condition looks stable."
        )
        
    monthly_income = incomes.annotate(
        month=ExtractMonth('date')
    ).values('month').annotate(
        total=Sum('amount')
    ).order_by('month')

    

    monthly_expense = expenses.annotate(
        month=ExtractMonth('date')
    ).values('month').annotate(
        total=Sum('amount')
    ).order_by('month')

    
    expense_values = []

    for item in monthly_expense:

     expense_values.append(
        float(item['total'])
    )

    predicted_expense = 0

    if len(expense_values) > 0:

     predicted_expense = round(

        np.mean(expense_values),

        2
    )

    goal = SavingsGoal.objects.filter(
    user=request.user
    ).first()

    remaining_goal = 0

    if goal:

        remaining_goal = (
        goal.target_amount - balance
    )

    
  
    context = {

        'incomes': incomes,
        'expenses': expenses,

        'total_income': total_income,
        'predicted_expense': predicted_expense,
        'total_expense': total_expense,
        'balance': balance,

        'ai_message': ai_message,

        'budget': budget,
        'warning': warning,
        'remaining_budget': remaining_budget,

        'food_total': food_total,
        'travel_total': travel_total,
        'shopping_total': shopping_total,
        'bills_total': bills_total,
        'entertainment_total': entertainment_total,

        'monthly_income': monthly_income,
        'monthly_expense': monthly_expense,

        'goal': goal,
        'remaining_goal': remaining_goal,
    }

    return render(
        request,
        'dashboard.html',
        context
    )

@login_required
def download_report(request):

    response = HttpResponse(
        content_type='application/pdf'
    )

    response['Content-Disposition'] = (
        'attachment; filename="report.pdf"'
    )

    p = canvas.Canvas(response)

    incomes = Income.objects.filter(
        user=request.user
    )

    expenses = Expense.objects.filter(
        user=request.user
    )

    total_income = incomes.aggregate(
        Sum('amount')
    )['amount__sum'] or 0

    total_expense = expenses.aggregate(
        Sum('amount')
    )['amount__sum'] or 0

    balance = total_income - total_expense

    y = 800

    p.drawString(
        100,
        y,
        "Personal Financial Report"
    )

    y -= 40

    p.drawString(
        100,
        y,
        f"Total Income: ₹ {total_income}"
    )

    y -= 30

    p.drawString(
        100,
        y,
        f"Total Expense: ₹ {total_expense}"
    )

    y -= 30

    p.drawString(
        100,
        y,
        f"Balance: ₹ {balance}"
    )

    y -= 50

    p.drawString(
        100,
        y,
        "Expenses:"
    )

    y -= 30

    for expense in expenses:

        p.drawString(

            100,
            y,

            f"{expense.category} - ₹ {expense.amount}"
        )

        y -= 20

    p.showPage()

    p.save()

    return response

@login_required
def export_excel(request):

    workbook = openpyxl.Workbook()

    sheet = workbook.active

    sheet.title = 'Expenses Report'

    headers = [

        'Category',
        'Amount',
        'Date'
    ]

    sheet.append(headers)

    expenses = Expense.objects.filter(
        user=request.user
    )

    for expense in expenses:

        sheet.append([

            expense.category,
            expense.amount,
            str(expense.date)
        ])

    response = HttpResponse(

        content_type=(
            'application/vnd.openxmlformats-'
            'officedocument.spreadsheetml.sheet'
        )
    )

    response['Content-Disposition'] = (
        'attachment; filename=expenses.xlsx'
    )

    workbook.save(response)

    return response

@login_required
def chatbot(request):

    reply = ""

    if request.method == 'POST':

        message = request.POST.get(
            'message'
        )

        completion = client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=[

                {
                    "role": "system",

                    "content":
                    (
                        "You are an AI financial advisor. "
                        "Give short financial advice."
                    )
                },

                {
                    "role": "user",

                    "content": message
                }
            ]
        )

        reply = completion.choices[0].message.content

    return render(

        request,

        'chatbot.html',

        {'reply': reply}
    )

@login_required
def profile(request):

    return render(
        request,
        'profile.html'
    )