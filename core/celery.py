import os
from celery import Celery

# 1. Указываем файл настроек Django по умолчанию
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings.base')

# 2. Создаем экземпляр Celery
app = Celery('core')

# 3. Читываем все настройки с префиксом CELERY_ из settings
app.config_from_object('django.conf:settings', namespace='CELERY')

# 4. Автоматически ищем tasks.py во всех приложениях из INSTALLED_APPS
app.autodiscover_tasks()
