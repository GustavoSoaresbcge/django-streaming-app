import os
from django.apps import AppConfig
from django.db.models.signals import post_migrate

def create_admin(sender, **kwargs):
    from .models import Usuario
    email = os.getenv("EMAIL_ADMIN")
    senha = os.getenv("SENHA_ADMIN")

    if not email or senha:
        return

    if not Usuario.objects.filter(email=email).exists():
        Usuario.objects.create_superuser(username="admin01", email=email, password=senha,
                                         is_active=True, is_staff=True)

class FilmeConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'filme'

    def ready(self):
        post_migrate.connect(create_admin, sender=self)