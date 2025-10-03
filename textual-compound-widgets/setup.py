"""
setup.py
========
Generated: 2025-09-24.1901
Purpose: Python package installer for Textual Compound Widgets

This setup.py allows other applications to install the compound widget library
as a proper Python package using pip.

Installation:
    pip install textual-compound-widgets

Usage:
    from textual_compound_widgets import LabeledInput, LabeledSelect
    from textual_compound_widgets.validation import validate_email
"""

from setuptools import setup, find_packages
import os

# Read the README file for long description
def read_readme():
    readme_path = os.path.join(os.path.dirname(__file__), 'README.md')
    if os.path.exists(readme_path):
        with open(readme_path, 'r', encoding='utf-8') as f:
            return f.read()
    return ""

# Read requirements from requirements.txt
def read_requirements():
    req_path = os.path.join(os.path.dirname(__file__), 'requirements.txt')
    if os.path.exists(req_path):
        with open(req_path, 'r', encoding='utf-8') as f:
            return [line.strip() for line in f if line.strip() and not line.startswith('#')]
    return ['textual>=0.40.0']

setup(
    name="textual-compound-widgets",
    version="1.0.0",
    author="George Magnuson",
    author_email="george@example.com",  # Update with your email
    description="Professional compound widget library for Textual framework with embedded labels and modular validation",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/georgemagnuson/textual-compound-widgets",
    project_urls={
        "Bug Tracker": "https://github.com/georgemagnuson/textual-compound-widgets/issues",
        "Documentation": "https://github.com/georgemagnuson/textual-compound-widgets#readme",
        "Source Code": "https://github.com/georgemagnuson/textual-compound-widgets",
    },
    packages=find_packages(exclude=["tests*", "demos*", "examples*"]),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Software Development :: User Interfaces",
        "Topic :: Terminals",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
        "Framework :: Textual",
    ],
    python_requires=">=3.8",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-asyncio>=0.21.0",
            "black>=22.0",
            "isort>=5.0",
            "mypy>=1.0",
        ],
    },
    keywords=[
        "textual",
        "tui",
        "terminal",
        "widgets",
        "forms", 
        "validation",
        "ui",
        "components",
        "compound-widgets",
        "embedded-labels",
    ],
    package_data={
        "textual_compound_widgets": [
            "styles/*.tcss",
            "*.tcss",
        ],
    },
    include_package_data=True,
    entry_points={
        "console_scripts": [
            # Add CLI entry points if needed
        ],
    },
    zip_safe=False,
)