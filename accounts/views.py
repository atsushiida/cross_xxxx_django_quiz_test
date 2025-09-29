from django.contrib import messages
from django.contrib.auth import login, authenticate
from django.contrib.auth.views import LoginView as BaseLoginView, LogoutView as BaseLogoutView
from django.shortcuts import redirect
from django.views.generic import TemplateView, CreateView
from django.urls import reverse_lazy
from .forms import SignUpForm, LoginForm

class RedirectView(TemplateView):
    def get(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('accounts:signup')
        else:
            return redirect('accounts:login')

class SignupView(CreateView):
    """ ユーザー登録用ビュー """
    form_class = SignUpForm # 作成した登録用フォームを設定
    template_name = "accounts/signup.html" 
    success_url = reverse_lazy("quizzes:quiz_list") # ユーザー作成後はクイズ一覧へ

    def form_valid(self, form):
        # ユーザー作成後にそのままログイン状態にする設定
        response = super().form_valid(form)
        account_id = form.cleaned_data.get("account_id")
        password = form.cleaned_data.get("password1")
        user = authenticate(account_id=account_id, password=password)
        login(self.request, user)
        return response

    def dispatch(self, request, *args, **kwargs):
        # すでにログインしている場合はクイズ一覧にリダイレクト
        if request.user.is_authenticated:
            return redirect('quizzes:quiz_list')
        return super().dispatch(request, *args, **kwargs)

# ログイン
class LoginView(BaseLoginView):
    form_class = LoginForm
    template_name = "accounts/login.html"
    
    def get_success_url(self):
        # ログイン成功後はクイズ一覧へ
        return reverse_lazy("quizzes:quiz_list")
    
    def dispatch(self, request, *args, **kwargs):
        # すでにログインしている場合はクイズ一覧にリダイレクト
        if request.user.is_authenticated:
            return redirect('quizzes:quiz_list')
        return super().dispatch(request, *args, **kwargs)

# ログアウト
class LogoutView(BaseLogoutView):
    success_url = reverse_lazy("accounts:index")
    def dispatch(self, request, *args, **kwargs):
        messages.success(request, "ログアウトしました。")
        return super().dispatch(request, *args, **kwargs)