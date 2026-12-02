from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.shortcuts import redirect, render


def auth(request):
    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST.get('username', ''),
            password=request.POST.get('password', ''),
        )
        if user is not None:
            login(request, user)
            return redirect('home')
        messages.error(request, 'ভুল ইউজারনেম বা পাসওয়ার্ড')

    return render(request, 'auth/login.html')
