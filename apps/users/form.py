from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

User = get_user_model()


class CustomUserCreationForm(UserCreationForm):
    """
    Кастомная форма создания пользователя.
    Созраняет пароль в хешированном виде.
    """

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2', 'phone', 'city', 'school')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        if commit:
            user.save()
        return user
