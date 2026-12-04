from django.contrib import auth, messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import redirect, render


def login(request):
    if request.method == "POST":
        email = request.POST.get("email", "").lower()
        password = request.POST.get("password", "")
        account = User.objects.filter(email=email).first()
        user = (
            auth.authenticate(username=account.username, password=password)
            if account
            else None
        )
        if user is not None:
            auth.login(request, user)
            messages.success(request, "登入成功！")
            return redirect("accounts:dashboard")
        messages.error(request, "電郵或密碼錯誤")
        return redirect("accounts:login")
    return render(request, "accounts/login.html")


def logout(request):
    if request.method == "POST":
        auth.logout(request)
        messages.info(request, "已登出")
    return redirect("home")


def register(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name", "")
        last_name = request.POST.get("last_name", "")
        username = request.POST.get("username", "")
        email = request.POST.get("email", "").lower()
        password = request.POST.get("password", "")
        password2 = request.POST.get("password2", "")

        if password != password2:
            messages.error(request, "兩次密碼不一致")
            return render(request, "accounts/register.html")
        if User.objects.filter(username=username).exists():
            messages.error(request, "用戶名稱已被使用")
            return render(request, "accounts/register.html")
        if User.objects.filter(email=email).exists():
            messages.error(request, "電郵已被使用")
            return render(request, "accounts/register.html")

        User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
        )
        messages.success(request, "註冊成功，請登入")
        return redirect("accounts:login")

    return render(request, "accounts/register.html")


@login_required
def dashboard(request):
    return render(request, "accounts/dashboard.html", {})
