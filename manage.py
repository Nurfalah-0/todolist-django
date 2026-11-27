r"""Django's command-line utility for administrative tasks.

Windows note: this file deliberately has no shebang line. The py launcher
honours `#!/usr/bin/env python`, which resolves to the first `python` on PATH
(here: Laragon's embedded 3.12, which has no Django). Without it, `py manage.py`
uses the default Python 3.14. Always run this project through `.venv`, for
example `run.bat` or `.venv\Scripts\python.exe manage.py ...`.
"""
import os
import sys


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'todolist_config.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
