"""
Proxy for core.models to simplify import statements and hide core package structure from client code.

isort:skip_file
"""

from django.apps import apps


if apps.is_installed("signoffs.contrib.signets"):
    pass

if apps.is_installed("signoffs.contrib.approvals"):
    pass
