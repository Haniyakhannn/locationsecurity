from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from . import views 

# ✅ Inline simple views using render()
def home(request):
    return render(request, "home.html")

def index_page(request):
    return render(request, "index.html")

def login_page(request):
    return render(request, "login.html")

def register_page(request):
    return render(request, "register.html")


urlpatterns = [
    path('admin/', admin.site.urls),

    # ✅ Template routes
    path('', home, name='home'),
    path('index/', index_page, name='index_page'),
    path('login/', login_page, name='login_page'),
    path('register/', register_page, name='register_page'),
    path('api/', include('users.urls')),     

    # ✅ JWT authentication routes
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # ✅ API routes from users app
    path('api/', include('users.urls')),
]
