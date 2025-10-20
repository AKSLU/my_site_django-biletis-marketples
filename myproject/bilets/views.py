from django.shortcuts import render
from .models import Ticket

def index(request):
    tickets = Ticket.objects.filter(is_available=True)
    return render(request, 'bilets.html', {'tickets': tickets})


