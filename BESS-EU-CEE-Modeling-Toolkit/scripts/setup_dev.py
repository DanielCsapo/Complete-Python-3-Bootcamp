#!/usr/bin/env python3
"""
Development setup script for BESS EU/CEE Modeling Toolkit
"""

import os
import sys
import subprocess
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n{'='*60}")
    print(f"Running: {description}")
    print(f"Command: {command}")
    print('='*60)
    
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print("✅ Success!")
        if result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error: {e}")
        if e.stderr:
            print(f"Error output: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    print("Checking Python version...")
    version = sys.version_info
    if version.major == 3 and version.minor >= 8:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} is not compatible. Requires Python 3.8+")
        return False

def setup_project():
    """Main setup function"""
    print("🚀 Setting up BESS EU/CEE Modeling Toolkit development environment")
    
    # Check Python version
    if not check_python_version():
        return False
    
    # Get project root
    project_root = Path(__file__).parent
    os.chdir(project_root)
    
    print(f"Project root: {project_root}")
    
    # Install requirements
    if not run_command(
        "pip install -r requirements.txt",
        "Installing Python dependencies"
    ):
        return False
    
    # Install package in development mode
    if not run_command(
        "pip install -e .",
        "Installing package in development mode"
    ):
        return False
    
    # Run basic tests
    if not run_command(
        "python -c 'import bess_toolkit; print(\"Package imported successfully\")'",
        "Testing package import"
    ):
        return False
    
    # Create necessary directories
    directories = [
        "bess_toolkit",
        "bess_toolkit/config",
        "bess_toolkit/models",
        "bess_toolkit/models/technical",
        "bess_toolkit/models/financial", 
        "bess_toolkit/models/market",
        "bess_toolkit/optimization",
        "bess_toolkit/data",
        "bess_toolkit/analysis",
        "bess_toolkit/utils",
        "bess_toolkit/tests",
        "notebooks/tutorials",
        "notebooks/examples",
        "docs",
        "data/sample",
        "scripts"
    ]
    
    print("\nCreating directory structure...")
    for directory in directories:
        dir_path = project_root / directory
        dir_path.mkdir(parents=True, exist_ok=True)
        # Create __init__.py files for Python packages
        if directory.startswith("bess_toolkit"):
            init_file = dir_path / "__init__.py"
            if not init_file.exists():
                init_file.write_text('"""BESS EU/CEE Modeling Toolkit"""\n')
        print(f"✅ Created {directory}")
    
    # Create basic configuration files
    config_files = {
        "bess_toolkit/__init__.py": '"""BESS EU/CEE Modeling Toolkit\n\nA comprehensive toolkit for techno-economic modeling of utility-scale\nBattery Energy Storage Systems in EU/CEE markets.\n"""\n\n__version__ = "0.1.0"\n__author__ = "BESS Toolkit Team"\n',
        "bess_toolkit/config/__init__.py": '"""Configuration management for BESS toolkit"""\n',
        "bess_toolkit/models/__init__.py": '"""Core modeling modules"""\n',
        "bess_toolkit/optimization/__init__.py": '"""Optimization algorithms and solvers"""\n',
        "bess_toolkit/data/__init__.py": '"""Data handling and processing"""\n',
        "bess_toolkit/analysis/__init__.py": '"""Analysis and reporting tools"""\n',
        "bess_toolkit/utils/__init__.py": '"""Utility functions and helpers"""\n',
        "bess_toolkit/tests/__init__.py": '"""Test suite for BESS toolkit"""\n'
    }
    
    print("\nCreating basic Python files...")
    for file_path, content in config_files.items():
        full_path = project_root / file_path
        if not full_path.exists():
            full_path.write_text(content)
            print(f"✅ Created {file_path}")
    
    # Create .gitignore
    gitignore_content = """# Byte-compiled / optimized / DLL files
__pycache__/
*.py[cod]
*$py.class

# C extensions
*.so

# Distribution / packaging
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST

# PyInstaller
*.manifest
*.spec

# Installer logs
pip-log.txt
pip-delete-this-directory.txt

# Unit test / coverage reports
htmlcov/
.tox/
.nox/
.coverage
.coverage.*
.cache
nosetests.xml
coverage.xml
*.cover
.hypothesis/
.pytest_cache/

# Translations
*.mo
*.pot

# Django stuff:
*.log
local_settings.py
db.sqlite3

# Flask stuff:
instance/
.webassets-cache

# Scrapy stuff:
.scrapy

# Sphinx documentation
docs/_build/

# PyBuilder
target/

# Jupyter Notebook
.ipynb_checkpoints

# IPython
profile_default/
ipython_config.py

# pyenv
.python-version

# celery beat schedule file
celerybeat-schedule

# SageMath parsed files
*.sage.py

# Environments
.env
.venv
env/
venv/
ENV/
env.bak/
venv.bak/

# Spyder project settings
.spyderproject
.spyproject

# Rope project settings
.ropeproject

# mkdocs documentation
/site

# mypy
.mypy_cache/
.dmypy.json
dmypy.json

# Pyre type checker
.pyre/

# Data files
data/raw/
data/processed/
*.csv
*.json
*.xlsx
*.h5
*.pkl

# Model files
models/
*.pkl
*.joblib

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db
"""
    
    gitignore_path = project_root / ".gitignore"
    if not gitignore_path.exists():
        gitignore_path.write_text(gitignore_content)
        print("✅ Created .gitignore")
    
    print("\n" + "="*60)
    print("🎉 Setup completed successfully!")
    print("="*60)
    print("\nNext steps:")
    print("1. Activate your virtual environment")
    print("2. Run 'pytest' to verify installation")
    print("3. Start with Task 1.1: Parameter Schema definition")
    print("4. Check PROJECT_PLAN.md for detailed guidance")
    print("\nHappy coding! 🚀")
    
    return True

if __name__ == "__main__":
    success = setup_project()
    sys.exit(0 if success else 1)