import subprocess
import sys

from django.conf import settings
from django.contrib.staticfiles.management.commands.runserver import (
    Command as StaticfilesRunserverCommand,
)


class Command(StaticfilesRunserverCommand):
    def handle(self, *args, **options):
        subprocess.run(
            [
                sys.executable,
                "-m",
                "mkdocs",
                "build",
                "--config-file",
                str(settings.PROJECT_ROOT / "mkdocs.yml"),
            ],
            cwd=settings.PROJECT_ROOT,
            check=True,
        )
        return super().handle(*args, **options)
