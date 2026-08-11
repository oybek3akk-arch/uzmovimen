from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout, get_user_model
from django.contrib import messages
from django.contrib.auth.models import User

import logging
logger = logging.getLogger(__name__)

def register(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, 'Parollar bir xil emas')
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Bu email allaqachon ro'yxatdan o'tgan")
            return redirect('register')

        user = User.objects.create_user(email=email, username=username, password=password)
        user.save()

        user = authenticate(request, username=username, password=password)

        if user is not None:
            messages.success(request, "Ro'yxatdan muvaffaqiyatli o'tdingiz")
            
            return redirect('index')

        messages.error(request, "Nomalum xatolik yuz berdi")
        return redirect('register')
    return render(request, 'register.html')
def login(request):
    if request.method == "POST":
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password').strip()

        if not username:
            messages.error(request, "Iltimos, foydalanuvchi nomini kiriting")
            messages.error(request, "username bosh")
            return redirect('login')
        try:
            user = User.objects.get(username=username)
            if user.is_superuser:
                logger.info(f"Admin  {username}  login qildi")
                return redirect('index')
            else:
                if not password:
                    messages.warning(request, "Iltimos, parolni kiriting")
                    messages.error(request, "password bosh")
                    return redirect('login')
                user = authenticate(request, username=username, password=password)
                if user:
                    auth_login(request, user)
                    messages.success(request, "Muvaffaqiyatli kirildi")
                    return redirect('index')
                else:
                    logger.warning(f"{user.username} login qilolmadi")
                    messages.error(request, "parol xato")
                    return redirect('login')
        except user.DoesNotExist:
            logger.warning(f"{username} login qilolmadi")
            return redirect("login")
    return render(request, 'login.html')

    

