from rest_framework import permissions


class IsTeacherOrReadOnly(permissions.BasePermission):
    """
    Разрешает чтение всем авторизованным.
    Создавать, менять и запрашивать отчеты может только пользователь с ролью 'teacher'.
    """

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        if request.method in permissions.SAFE_METHODS:
            return True

        return getattr(request.user, 'role', None) == 'teacher'
