from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Кастомная модель пользователя с разделением ролей
    """
    ROLE_CHOICES = (
        ('teacher', 'Учитель'),
        ('student', 'Студент'),
    )
    role = models.CharField(
        max_length=10, 
        choices=ROLE_CHOICES, 
        default='student',
        verbose_name="Роль"
    )

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"


class Lesson(models.Model):
    """
    Модель Урока
    """
    title = models.CharField(max_length=255, verbose_name="Название урока")
    content = models.TextField(verbose_name="Содержание")
    teacher = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='lessons',
        verbose_name="Преподаватель"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
