from django.db import migrations

COURSES = [
    ('Python для початківців',         'programming', 'Основи Python: змінні, цикли, функції, ООП.', 8),
    ('Web-розробка: HTML та CSS',       'programming', 'Створюй веб-сторінки з нуля.', 6),
    ('Алгоритми та структури даних',    'programming', 'Сортування, пошук, складні структури.', 10),
    ('Алгебра та геометрія',            'math',        'Поглиблений курс для підготовки до НМТ.', 12),
    ('Теорія ймовірностей',             'math',        'Основи статистики і ймовірностей.', 6),
    ('Фізика: механіка та оптика',      'science',     'Практичний курс з лабораторними роботами.', 10),
    ('Хімія',                           'science',     'Органічна та неорганічна хімія.', 8),
    ('Англійська: Upper-Intermediate',  'languages',   'Читання, письмо, аудіювання, розмова.', 12),
    ('Польська для початківців',        'languages',   'Базовий курс польської мови.', 8),
    ('Малювання та ілюстрація',         'arts',        'Від скетчів до цифрового мистецтва.', 6),
]


def add_courses(apps, schema_editor):
    Course = apps.get_model('polls', 'Course')
    for name, cat, desc, dur in COURSES:
        Course.objects.create(name=name, category=cat, description=desc,
                              duration_weeks=dur, max_students=20, is_active=True)


def remove_courses(apps, schema_editor):
    apps.get_model('polls', 'Course').objects.all().delete()


class Migration(migrations.Migration):
    dependencies = [('polls', '0001_initial')]
    operations   = [migrations.RunPython(add_courses, remove_courses)]
