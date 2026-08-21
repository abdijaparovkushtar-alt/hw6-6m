from django.urls import path

from apps.testapp.views import (
    LessonReportExportView,
    LessonCreateView,
)


urlpatterns = [
    # Создание урока
    # POST /api/v1/lessons/create/
    path(
        'lessons/create/',
        LessonCreateView.as_view(),
        name='lesson-create'
    ),

    # Экспорт отчета по уроку
    # POST /api/v1/lessons/<lesson_id>/export/
    path(
        'lessons/<int:lesson_id>/export/',
        LessonReportExportView.as_view(),
        name='lesson-export'
    ),
]