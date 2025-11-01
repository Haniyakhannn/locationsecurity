# frontend/views.py

from django.shortcuts import render

# View function for the login page (index.html is a common name for the root)
def login_page(request):
    # This must match the name of your login template file (e.g., 'index.html')
    return render(request, 'index.html') 

# View function for the protected home page
def home_page(request):
    # This must match the name of your home template file (e.g., 'home.html')
    return render(request, 'home.html')