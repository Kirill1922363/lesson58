from django.db import migrations, models
import django.core.validators
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True
    dependencies = [('auth', '0012_alter_user_first_name_max_length')]

    operations = [
        migrations.CreateModel(
            name='StudentProfile',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ('age', models.PositiveSmallIntegerField(
                    validators=[
                        django.core.validators.MinValueValidator(12),
                        django.core.validators.MaxValueValidator(18),
                    ],
                    verbose_name='Вік'
                )),
                ('phone', models.CharField(
                    max_length=13,
                    validators=[django.core.validators.RegexValidator(
                        regex=r'^\+380\d{9}$',
                        message='Формат: +380XXXXXXXXX'
                    )],
                    verbose_name='Телефон'
                )),
                ('user', models.OneToOneField(
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name='profile',
                    to='auth.user'
                )),
            ],
            options={'verbose_name': 'Профіль учня', 'verbose_name_plural': 'Профілі учнів'},
        ),
    ]
