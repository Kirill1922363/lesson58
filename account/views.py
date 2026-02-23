from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import StudentRegistrationForm
from polls.forms import EnrollmentFormSet
from polls.models import Enrollment


def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        user_form = StudentRegistrationForm(request.POST)
        formset   = EnrollmentFormSet(request.POST, prefix='courses')

        if user_form.is_valid() and formset.is_valid():
            user = user_form.save()

            # Зберігаємо записи на курси
            for form in formset:
                if form.cleaned_data.get('course'):
                    Enrollment.objects.create(
                        student=user,
                        course=form.cleaned_data['course'],
                        priority=int(form.cleaned_data['priority']),
                    )

            login(request, user)
            messages.success(request, f'Вітаємо, {user.first_name}! Реєстрацію завершено.')
            return redirect('dashboard')
    else:
        user_form = StudentRegistrationForm()
        formset   = EnrollmentFormSet(prefix='courses')

    return render(request, 'registration/register.html', {
        'user_form': user_form,
        'formset':   formset,
    })


@login_required
def profile(request):
    return render(request, 'account/profile.html')
