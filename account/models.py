from django.db import models
from django.contrib.auth.models import User
from django.core.validators import RegexValidator, MinValueValidator, MaxValueValidator


class StudentProfile(models.Model):
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name='profile'
    )
    age = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(12), MaxValueValidator(18)],
        verbose_name='Вік'
    )
    phone = models.CharField(
        max_length=13,
        validators=[
            RegexValidator(
                regex=r'^\+380\d{9}$',
                message='Формат: +380XXXXXXXXX'
            )
        ],
        verbose_name='Телефон'
    )

    def __str__(self):
        return f'{self.user.get_full_name()} | {self.user.username}'

    class Meta:
        verbose_name = 'Профіль учня'
        verbose_name_plural = 'Профілі учнів'
