"""
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

Setup file for DocIndianaBones package.
"""

from setuptools import setup, find_packages

setup(
    name="docindianabones",
    version="0.1.0",
    description="Document excavation and curation pipeline for HaiberDyn",
    author="HaiberDyn",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    python_requires=">=3.10",
    install_requires=[
        "requests>=2.28.0",
        "numpy>=1.24.0",
        "typing-extensions>=4.0.0",
        "Flask>=3.0.0",
        "PyYAML>=6.0.0",
        "watchdog>=3.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-cov>=4.0.0",
        ],
    },
)
