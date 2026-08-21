from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from apps.testapp.models import Lesson
from apps.testapp.permissions import IsTeacherOrReadOnly
from apps.testapp.serializers import LessonSerializer
from apps.testapp.tasks import (
    generate_and_send_lesson_report_task,
    send_welcome_email_task,
    send_new_lesson_notification,
)


class LessonReportExportView(APIView):
    """Эндпоинт генерации отчета по уроку"""
    permission_classes = [IsTeacherOrReadOnly]

    def post(self, request, lesson_id):
        # 1. Проверяем наличие урока в БД
        lesson = get_object_or_404(Lesson, id=lesson_id)

        # 2. Передаем задачу в Celery через .delay()
        generate_and_send_lesson_report_task.delay(
            lesson.id,
            request.user.email
        )

        # 3. Мгновенный ответ клиенту
        return Response(
            {
                "detail": (
                    f"Отчет по уроку '{lesson.title}' "
                    f"формируется и будет отправлен на {request.user.email}."
                )
            },
            status=status.HTTP_202_ACCEPTED
        )


class LessonCreateView(APIView):
    """Создание нового урока и фоновая рассылка студентам"""
    permission_classes = [IsTeacherOrReadOnly]

    def post(self, request):
        # Проверяем данные
        serializer = LessonSerializer(data=request.data)

        if serializer.is_valid():
            # Создаем урок и автоматически назначаем текущего пользователя учителем
            lesson = serializer.save(teacher=request.user)

            # Передаем отправку уведомлений Celery
            send_new_lesson_notification.delay(
                lesson.id,
                lesson.title
            )

            # Сразу возвращаем ответ
            return Response(
                {
                    "status": "Урок создан, уведомления отправляются"
                },
                status=status.HTTP_201_CREATED
            )

        # Если данные неправильные
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )