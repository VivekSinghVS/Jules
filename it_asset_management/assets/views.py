from django.shortcuts import render, redirect
from .models import Hardware, Server, Mobile, ServiceRequest

def dashboard(request):
    context = {
        'hardware_count': Hardware.objects.count(),
        'server_count': Server.objects.count(),
        'mobile_count': Mobile.objects.count(),
        'open_requests': ServiceRequest.objects.filter(status='Open').count()
    }
    return render(request, 'assets/dashboard.html', context)

def reports(request):
    context = {
        'hardware': Hardware.objects.all(),
        'servers': Server.objects.all(),
    }
    return render(request, 'assets/reports.html', context)

def service_request(request):
    if request.method == 'POST':
        requester = request.POST.get('requester')
        issue_description = request.POST.get('issue_description')
        if requester and issue_description:
            ServiceRequest.objects.create(requester=requester, issue_description=issue_description)
            return redirect('dashboard')

    return render(request, 'assets/service_request.html')
