"""Setup script for COMPASS framework."""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="compass-framework",
    version="0.1.0",
    author="COMPASS Framework Contributors",
    author_email="compass@example.com",
    description="A Hybrid Multi-Agent Collaboration Framework for Software Development",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/[your-username]/COMPASS",
    packages=find_packages(exclude=["tests", "experiments", "examples"]),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-cov>=4.1.0",
            "black>=23.10.0",
            "isort>=5.12.0",
            "pre-commit>=3.5.0",
        ],
        "docs": [
            "mkdocs>=1.5.0",
            "mkdocs-material>=9.4.0",
            "mkdocstrings>=0.23.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "compass=compass.cli:main",
        ],
    },
    include_package_data=True,
    package_data={
        "compass": ["templates/*.jinja2", "configs/*.yaml"],
    },
)