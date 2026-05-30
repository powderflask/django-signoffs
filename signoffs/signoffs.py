"""
Proxy for Signoff Types to simplify import statements and hide core package structure from client code.

isort:skip_file
"""

from django.apps import apps


if apps.is_installed("signoffs.contrib.signets"):
    pass
