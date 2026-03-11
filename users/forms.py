from django.contrib.auth.forms import UserChangeForm, UserCreationForm
from django.forms import BooleanField, ModelForm

from users.models import User


class StyleFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for fild_name, fild in self.fields.items():
            if isinstance(fild, BooleanField):
                fild.widget.attrs["class"] = "form-check-input"
            else:
                fild.widget.attrs["class"] = "form-control"


class UserRegisterForm(StyleFormMixin, UserCreationForm):
    class Meta:
        model = User
        fields = ("email", "password1", "password2")


class ProfileForm(StyleFormMixin, ModelForm):
    class Meta:
        model = User
        fields = (
            "nik_name",
            "email",
            "phone_number",
            "avatar",
            "country",
            "is_blocked",
        )


class UserProfileForm(StyleFormMixin, UserChangeForm):
    password = None

    class Meta:
        model = User
        fields = [
            "nik_name",
            "email",
            "phone_number",
            "avatar",
            "country",
            "is_blocked",
        ]
