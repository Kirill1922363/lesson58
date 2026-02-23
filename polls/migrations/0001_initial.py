from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True
    dependencies = [('auth', '0012_alter_user_first_name_max_length')]

    operations = [
        migrations.CreateModel(
            name='Course',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ('name', models.CharField(max_length=200, verbose_name='Назва')),
                ('description', models.TextField(verbose_name='Опис')),
                ('category', models.CharField(
                    choices=[
                        ('programming', 'Програмування'), ('math', 'Математика'),
                        ('science', 'Природничі науки'), ('languages', 'Мови'), ('arts', 'Мистецтво'),
                    ],
                    max_length=50, verbose_name='Категорія'
                )),
                ('duration_weeks', models.PositiveSmallIntegerField(verbose_name='Тижнів')),
                ('max_students', models.PositiveSmallIntegerField(default=20, verbose_name='Макс. учнів')),
                ('is_active', models.BooleanField(default=True, verbose_name='Активний')),
            ],
            options={'verbose_name': 'Курс', 'verbose_name_plural': 'Курси', 'ordering': ['category', 'name']},
        ),
        migrations.CreateModel(
            name='Enrollment',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ('priority', models.PositiveSmallIntegerField(
                    choices=[(1, '1 — Найвищий'), (2, '2 — Середній'), (3, '3 — Нижчий')],
                    verbose_name='Пріоритет'
                )),
                ('enrolled_at', models.DateTimeField(auto_now_add=True)),
                ('course', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='enrollments', to='polls.course')),
                ('student', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='enrollments', to='auth.user')),
            ],
            options={
                'verbose_name': 'Запис на курс', 'verbose_name_plural': 'Записи на курси',
                'ordering': ['priority'],
                'unique_together': {('student', 'course'), ('student', 'priority')},
            },
        ),
    ]
