from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import ClimateAction
from .forms import ClimateActionForm
from django.db.models import Sum

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def action_list(request):
    actions = ClimateAction.objects.filter(user=request.user)
    total_co2 = actions.aggregate(Sum('co2_saved'))['co2_saved__sum'] or 0
    total_points = actions.aggregate(Sum('points'))['points__sum'] or 0  # Add total points
    return render(request, 'actions/action_list.html', {'actions': actions, 'total_co2': total_co2, 'total_points': total_points})

@login_required
def action_create(request):
    if request.method == 'POST':
        form = ClimateActionForm(request.POST)
        if form.is_valid():
            action = form.save(commit=False)
            action.user = request.user
            if action.category == 'transport' and 'bike' in action.title.lower():
                action.co2_saved = 2.0  # Example CO2 estimation
            action.points = int(action.co2_saved * 10)  # Calculate points (10 per kg CO2)
            action.save()
            return redirect('action_list')
    else:
        form = ClimateActionForm()
    return render(request, 'actions/action_form.html', {'form': form})

@login_required
def action_update(request, pk):
    action = get_object_or_404(ClimateAction, pk=pk, user=request.user)
    if request.method == 'POST':
        form = ClimateActionForm(request.POST, instance=action)
        if form.is_valid():
            action = form.save(commit=False)
            action.points = int(action.co2_saved * 10)  # Update points
            action.save()
            return redirect('action_list')
    else:
        form = ClimateActionForm(instance=action)
    return render(request, 'actions/action_form.html', {'form': form})

@login_required
def action_delete(request, pk):
    action = get_object_or_404(ClimateAction, pk=pk, user=request.user)
    if request.method == 'POST':
        action.delete()
        return redirect('action_list')
    return render(request, 'actions/action_delete.html', {'action': action})

@login_required
def dashboard(request):
    actions = ClimateAction.objects.filter(user=request.user)
    total_co2 = actions.aggregate(Sum('co2_saved'))['co2_saved__sum'] or 0
    total_points = actions.aggregate(Sum('points'))['points__sum'] or 0  # Add total points
    categories = actions.values('category').annotate(total_co2=Sum('co2_saved'), total_points=Sum('points'))  # Add points to chart
    return render(request, 'actions/dashboard.html', {'total_co2': total_co2, 'total_points': total_points, 'categories': categories})