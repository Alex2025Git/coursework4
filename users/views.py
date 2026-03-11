import secrets

from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse, reverse_lazy
from django.views.generic import (CreateView, DeleteView, DetailView, ListView,
                                  UpdateView)

from config.settings import EMAIL_HOST_USER
from users.forms import ProfileForm, UserRegisterForm
from users.models import User


class UserCreateView(CreateView):
    model = User
    form_class = UserRegisterForm
    success_url = reverse_lazy("users:login")

    def form_valid(self, form):
        user = form.save()
        user.is_active = False
        token = secrets.token_hex(16)
        user.token = token
        user.save()

        host = self.request.get_host()
        url = f"http://{host}/users/email_confirm/{token}/"

        send_mail(
            subject="Подтверждение регистрации",
            message=f"Добрый день, перейдите по ссылке для подтверждения регистрации: {url}",
            from_email=EMAIL_HOST_USER,
            recipient_list=[user.email],
        )

        return super().form_valid(form)


def email_confirm_view(request, token):
    user = get_object_or_404(User, token=token)
    user.is_active = True
    user.save()

    return redirect(reverse("users:login"))


def logout_view(request):
    logout(request)

    return redirect(reverse("users:login"))


class UserUpdateView(UpdateView):
    model = User
    form_class = ProfileForm

    def get_success_url(self):
        return reverse_lazy("users:user_detail", kwargs={"pk": self.object.pk})


class UserDetailView(DetailView):
    model = User
    success_url = reverse_lazy("catalog:main")


class UserDeleteView(DeleteView):
    model = User
    success_url = reverse_lazy("users:login")


class UserListView(LoginRequiredMixin, UserPassesTestMixin, ListView):
    """View for managers to see all users"""

    model = User
    template_name = "users/user_list.html"
    context_object_name = "users"
    paginate_by = 20

    def test_func(self):
        return self.request.user.is_staff

    def handle_no_permission(self):
        messages.error(self.request, "У вас нет прав для просмотра этой страницы")
        return redirect("index")


@login_required
def toggle_user_active(request, pk):
    """Toggle user active status (for managers)"""
    if not request.user.is_staff:
        messages.error(request, "У вас нет прав для выполнения этого действия")
        return redirect("index")

    user = get_object_or_404(User, pk=pk)
    if user != request.user:  # Prevent deactivating yourself
        user.is_blocked = not user.is_blocked
        user.save()
        status = "активирован" if user.is_blocked else "заблокирован"
        messages.success(request, f"Пользователь {user.email} успешно {status}")
    else:
        messages.error(request, "Вы не можете заблокировать самого себя")

    return redirect("users:user_list")
