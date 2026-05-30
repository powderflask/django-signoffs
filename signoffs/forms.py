"""
Proxy for signoffs.core.forms to simplify import statements and hide core package structure from client code.

    isort:skip_file
"""

from django.apps import apps


if apps.is_installed("signoffs.contrib.approvals"):
    pass
