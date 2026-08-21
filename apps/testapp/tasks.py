import time
from celery import shared_task
from django.core.mail import send_mail

from apps.testapp.models import User


@shared_task
def send_welcome_email_task(user_email, username):
    """Фоновая отправка приветственного письма при регистрации"""
    time.sleep(3)  # Имитация работы с SMTP-сервером
    print(f"[EMAIL SUCCESS] Письмо отправлено на {user_email} для {username}")
    return True

    
@shared_task
def generate_and_send_lesson_report_task(lesson_id, teacher_email):
    """Тяжелая фоновая задача генерации отчета по уроку"""
    time.sleep(5)  # Имитация сбора аналитики и генерации PDF
    print(f"[REPORT SUCCESS] Отчет по уроку #{lesson_id} отправлен преподавателю на {teacher_email}")
    return f"Report_{lesson_id}_Ready"


@shared_task
def send_daily_teacher_analytics():
    """Ежедневная периодическая задача (Celery Beat)"""
    print("[BEAT SUCCESS] Ежедневная аналитика собрана и расслана всем учителям.")
    return True


@shared_task
def send_new_lesson_notification(lesson_id, lesson_title):
    """Отправляет уведомление всем активным студентам о новом уроке."""

    time.sleep(3)

    students = User.objects.filter(
        role='student',
        is_active=True
    )

    emails = list(
        students.values_list('email', flat=True)
    )

    if emails:
        send_mail(
            subject=f'Новый урок: {lesson_title}',
            message=(
                f'Добавлен новый урок "{lesson_title}".\n'
                f'ID урока: {lesson_id}'
            ),
            from_email=None,
            recipient_list=emails,
        )

    return True