from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum
from datetime import datetime
from .forms import ExpenseForm
from .models import Expense

from django.contrib.auth.forms import UserCreationForm

from django.contrib.auth import login , logout, authenticate

from django.contrib.auth.forms import AuthenticationForm

from django.contrib.auth.decorators import login_required

@login_required
def home(request):

    expenses = Expense.objects.filter(
        user=request.user
    ).order_by('-date')

    total_expense = expenses.aggregate(
        Sum('amount')
    )['amount__sum']

    if total_expense is None:
        total_expense = 0

    current_month = datetime.now().month

    monthly_expense = expenses.filter(
        date__month=current_month
    ).aggregate(
        Sum('amount')
    )['amount__sum']

    if monthly_expense is None:
        monthly_expense = 0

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

    return render(request, 'home.html', {

        'expenses': expenses,

        'total_expense': total_expense,

        'monthly_expense': monthly_expense,

        'food_total': food_total,

        'travel_total': travel_total,

        'shopping_total': shopping_total,

        'bills_total': bills_total,
    })

@login_required
def add_expense(request):

    if request.method == 'POST':

        form = ExpenseForm(request.POST)

        if form.is_valid():

            expense = form.save(commit=False)

            expense.user = request.user

            expense.save()

            return redirect('home')

    else:

        form = ExpenseForm()

    return render(request, 'add_expense.html', {
        'form': form
    })

@login_required
def edit_expense(request, id):

    expense = get_object_or_404(
        Expense,
        id=id,
        user=request.user
    )

    if request.method == 'POST':

        form = ExpenseForm(
            request.POST,
            instance=expense
        )

        if form.is_valid():

            form.save()

            return redirect('home')

    else:

        form = ExpenseForm(instance=expense)

    return render(request, 'edit_expense.html', {
        'form': form
    })


@login_required
def delete_expense(request, id):

    expense = get_object_or_404(
        Expense,
        id=id,
        user=request.user
    )

    expense.delete()

    return redirect('home')



def register_view(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect('home')

    else:

        form = UserCreationForm()

    return render(request, 'register.html', {
        'form': form
    })


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)

        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')

            user = authenticate(
                username=username,
                password=password
            )
            if user is not None:
                login(request,user)

                return redirect('home')

    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {
        'form':form
    })



def logout_view(request):
    logout(request)

    return redirect('login')