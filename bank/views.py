from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.db.models import Sum
from .models import BloodStock, Donor, Request
from .forms import DonorForm, RequestForm, BloodStockForm


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        user = authenticate(request, username=request.POST['username'], password=request.POST['password'])
        if user:
            login(request, user)
            return redirect('dashboard')
        messages.error(request, 'Invalid credentials.')
    return render(request, 'registration/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard(request):
    stocks = BloodStock.objects.all().order_by('blood_group')
    total_units = stocks.aggregate(total=Sum('units'))['total'] or 0
    donor_count = Donor.objects.count()
    pending_requests = Request.objects.filter(status='pending').count()
    context = {
        'stocks': stocks,
        'total_units': total_units,
        'donor_count': donor_count,
        'pending_requests': pending_requests,
    }
    return render(request, 'bank/dashboard.html', context)


@login_required
def donor_list(request):
    donors = Donor.objects.all().order_by('-donated_on')
    return render(request, 'bank/donor_list.html', {'donors': donors})


@login_required
def add_donor(request):
    form = DonorForm(request.POST or None)
    if form.is_valid():
        donor = form.save()
        stock, _ = BloodStock.objects.get_or_create(blood_group=donor.blood_group)
        stock.units += donor.units_donated
        stock.save()
        messages.success(request, f'Donor {donor.name} added and stock updated.')
        return redirect('donor_list')
    return render(request, 'bank/donor_form.html', {'form': form, 'title': 'Add Donor'})


@login_required
def delete_donor(request, pk):
    donor = get_object_or_404(Donor, pk=pk)
    if request.method == 'POST':
        donor.delete()
        messages.success(request, 'Donor record deleted.')
        return redirect('donor_list')
    return render(request, 'bank/confirm_delete.html', {'obj': donor, 'type': 'Donor'})


@login_required
def request_list(request):
    requests = Request.objects.all().order_by('-requested_on')
    return render(request, 'bank/request_list.html', {'requests': requests})


@login_required
def add_request(request):
    form = RequestForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Blood request submitted.')
        return redirect('request_list')
    return render(request, 'bank/request_form.html', {'form': form, 'title': 'New Blood Request'})


@login_required
def update_request_status(request, pk, action):
    blood_request = get_object_or_404(Request, pk=pk)
    if action == 'approve':
        stock = get_object_or_404(BloodStock, blood_group=blood_request.blood_group)
        if stock.units >= blood_request.units_required:
            stock.units -= blood_request.units_required
            stock.save()
            blood_request.status = 'approved'
            blood_request.save()
            messages.success(request, 'Request approved and stock updated.')
        else:
            messages.error(request, f'Insufficient stock for {blood_request.blood_group}.')
    elif action == 'reject':
        blood_request.status = 'rejected'
        blood_request.save()
        messages.warning(request, 'Request rejected.')
    return redirect('request_list')


@login_required
def stock_list(request):
    stocks = BloodStock.objects.all().order_by('blood_group')
    form = BloodStockForm(request.POST or None)
    if form.is_valid():
        blood_group = form.cleaned_data['blood_group']
        stock, _ = BloodStock.objects.get_or_create(blood_group=blood_group)
        stock.units = form.cleaned_data['units']
        stock.save()
        messages.success(request, 'Stock updated.')
        return redirect('stock_list')
    return render(request, 'bank/stock_list.html', {'stocks': stocks, 'form': form})
