from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.core.validators import RegexValidator

from .models import StudentProfile


class StudentRegistrationForm(UserCreationForm):
    # ── Додаткові поля ────────────────────────────────────────────
    first_name = forms.CharField(
        label='Ім\'я',
        max_length=50,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
    )
    last_name = forms.CharField(
        label='Прізвище',
        max_length=50,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
    )
    email = forms.EmailField(
        label='Email',
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control'}),
    )
    age = forms.IntegerField(
        label='Вік',
        min_value=12,
        max_value=18,
        help_text='Від 12 до 18 років',
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '14'}),
    )
    phone = forms.CharField(
        label='Телефон',
        max_length=13,
        validators=[
            RegexValidator(
                regex=r'^\+380\d{9}$',
                message='Введіть номер у форматі +380XXXXXXXXX'
            )
        ],
        help_text='Формат: +380XXXXXXXXX',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+380671234567'}),
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = (
            'username',
            'first_name', 'last_name', 'email',
            'age', 'phone',
            'password1', 'password2',
        )
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs['class'] = 'form-control'
        self.fields['password2'].widget.attrs['class'] = 'form-control'

    # ── Валідація унікальності email ──────────────────────────────
    def clean_email(self):
        email = self.cleaned_data['email'].lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('Користувач з таким email вже існує.')
        return email

    # ── Валідація віку ────────────────────────────────────────────
    def clean_age(self):
        age = self.cleaned_data['age']
        if not (12 <= age <= 18):
            raise forms.ValidationError('Вік має бути від 12 до 18 років.')
        return age

    # ── Збереження: User + StudentProfile ────────────────────────
    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data['first_name']
        user.last_name  = self.cleaned_data['last_name']
        user.email      = self.cleaned_data['email']
        if commit:
            user.save()
            StudentProfile.objects.create(
                user=user,
                age=self.cleaned_data['age'],
                phone=self.cleaned_data['phone'],
            )
        return user
