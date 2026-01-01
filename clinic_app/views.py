from django.shortcuts import render
from .models import Appointment
from .forms import AppointmentForm
from django.http import HttpResponse

# Create your views here.

def create_appointment(request):
    form = AppointmentForm()
    template_name='clinic_app/form.html' 
    context = {'form' : form}

    if request.method == 'POST':
        form= AppointmentForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return HttpResponse('Appointment Booked..!')

    return render(request,template_name,context)