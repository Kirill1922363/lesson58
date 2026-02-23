from django import forms
from django.forms import BaseFormSet, formset_factory

from .models import Course, Enrollment


class CourseEnrollmentForm(forms.Form):
    """Один рядок у formset — курс + пріоритет."""

    course = forms.ModelChoiceField(
        queryset=Course.objects.filter(is_active=True),
        label='Курс',
        empty_label='— оберіть курс —',
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'}),
    )
    priority = forms.ChoiceField(
        choices=[('', '—')] + list(Enrollment.PRIORITY_CHOICES),
        label='Пріоритет',
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'}),
    )

    def clean(self):
        cleaned = super().clean()
        course   = cleaned.get('course')
        priority = cleaned.get('priority')

        # Обидва поля — або обидва заповнені, або обидва порожні
        if course and not priority:
            raise forms.ValidationError('Вкажіть пріоритет для обраного курсу.')
        if priority and not course:
            raise forms.ValidationError('Оберіть курс для вказаного пріоритету.')

        return cleaned


class BaseEnrollmentFormSet(BaseFormSet):
    """
    Міжформова валідація:
      - курси не повторюються
      - пріоритети унікальні (1, 2, 3)
    """

    def clean(self):
        if any(self.errors):
            return

        courses_seen    = []
        priorities_seen = []

        for form in self.forms:
            data = form.cleaned_data
            if not data:
                continue

            course   = data.get('course')
            priority = data.get('priority')

            if not course:
                continue  # порожній рядок — пропускаємо

            # ── Дублікат курсу ──────────────────────────────────
            if course in courses_seen:
                raise forms.ValidationError(
                    f'Курс "{course}" обрано двічі. Кожен курс має бути унікальним.'
                )
            courses_seen.append(course)

            # ── Дублікат пріоритету ─────────────────────────────
            if priority and priority in priorities_seen:
                raise forms.ValidationError(
                    f'Пріоритет {priority} використовується двічі. '
                    f'Пріоритети мають бути унікальними (1, 2, 3).'
                )
            if priority:
                priorities_seen.append(priority)


# Готовий formset: 3 рядки, максимум 3
EnrollmentFormSet = formset_factory(
    CourseEnrollmentForm,
    formset=BaseEnrollmentFormSet,
    extra=3,
    max_num=3,
    validate_max=True,
)
