from rest_framework import serializers

from apps.testapp.models import Lesson


class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ['id', 'title', 'content', 'teacher', 'created_at']
        read_only_fields = ['id', 'teacher', 'created_at']