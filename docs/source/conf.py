# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os
import sys
import django

# Add the project root directory to the Python path.
sys.path.insert(0, os.path.abspath("../.."))

# Configure Django settings.
os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "news_project.settings",
)

django.setup()

# -- Project information -----------------------------------------------------

project = "News Application"
copyright = "2026, CJ Smit"
author = "CJ Smit"
release = "1.0"

# -- General configuration ---------------------------------------------------

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
]

templates_path = ["_templates"]
exclude_patterns = []

# -- Options for HTML output -------------------------------------------------

html_theme = "sphinx_rtd_theme"
html_static_path = ["_static"]
