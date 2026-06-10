from django.shortcuts import render
def home(request):
    return render(request, 'home.html')

def house_list(request):
    return render(request, 'house_list.html')
def house_detail(request):
    return render(request, 'house_detail.html')
# Create your views here.
