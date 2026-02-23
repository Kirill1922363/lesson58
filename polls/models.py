from django.db import models
from django.contrib.auth.models import User


class Course(models.Model):
    CATEGORY_CHOICES = [
        ('programming', 'Програмування'),
        ('math',        'Математика'),
        ('science',     'Природничі науки'),
        ('languages',   'Мови'),
        ('arts',        'Мистецтво'),
    ]

    name           = models.CharField(max_length=200, verbose_name='Назва')
    description    = models.TextField(verbose_name='Опис')
    category       = models.CharField(max_length=50, choices=CATEGORY_CHOICES, verbose_name='Категорія')
    duration_weeks = models.PositiveSmallIntegerField(verbose_name='Тижнів')
    max_students   = models.PositiveSmallIntegerField(default=20, verbose_name='Макс. учнів')
    is_active      = models.BooleanField(default=True, verbose_name='Активний')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name        = 'Курс'
        verbose_name_plural = 'Курси'
        ordering            = ['category', 'name']


class Enrollment(models.Model):
    PRIORITY_CHOICES = [
        (1, '1 — Найвищий'),
        (2, '2 — Середній'),
        (3, '3 — Нижчий'),
    ]

    student     = models.ForeignKey(User,   on_delete=models.CASCADE, related_name='enrollments')
    course      = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    priority    = models.PositiveSmallIntegerField(choices=PRIORITY_CHOICES, verbose_name='Пріоритет')
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = 'Запис на курс'
        verbose_name_plural = 'Записи на курси'
        ordering            = ['priority']
        unique_together     = [
            ('student', 'course'),    # один курс — один раз
            ('student', 'priority'),  # пріоритети унікальні
        ]

    def __str__(self):
        return f'{self.student.username} → {self.course.name} (пріоритет {self.priority})'
