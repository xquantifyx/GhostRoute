#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GhostRoute Setup Script

Author: Gh0st
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README for long description
readme_file = Path(__file__).parent / "docs" / "README.md"
long_description = readme_file.read_text(encoding='utf-8') if readme_file.exists() else ""

setup(
    name="ghostroute",
    version="2.0.0",
    author="Gh0st",
    author_email="",
    description="Professional Network Proxy Toolkit",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/strategicage/GhostRoute",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: System Administrators",
        "Intended Audience :: Developers",
        "Topic :: Internet :: Proxy Servers",
        "Topic :: System :: Networking",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: POSIX :: Linux",
        "Operating System :: Unix",
    ],
    python_requires=">=3.7",
    install_requires=[
        # Core has no external dependencies (uses stdlib only)
    ],
    extras_require={
        "tools": [
            "requests>=2.25.0",
        ],
        "dev": [
            "pytest>=6.0",
            "black>=21.0",
            "flake8>=3.9",
            "mypy>=0.900",
        ],
    },
    entry_points={
        "console_scripts": [
            "ghostroute=cli.main:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
    keywords="proxy tunnel network hysteria2 vmess vless cloudflare obfuscation",
    project_urls={
        "Bug Reports": "https://github.com/strategicage/GhostRoute/issues",
        "Source": "https://github.com/strategicage/GhostRoute",
        "Documentation": "https://github.com/strategicage/GhostRoute/tree/main/docs",
    },
)
