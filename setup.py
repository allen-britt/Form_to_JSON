from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="va-dmv-converter",
    version="0.1.0",
    author="VA DMV Tools Team",
    author_email="dmv-tools@va.gov",
    description="Secure PDF and text to JSON converter for VA DMV",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/va-dmv/data-converter",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Intended Audience :: Government",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        "PyPDF2>=3.0.0",
        "python-magic>=0.4.24",
        "jsonschema>=4.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=6.0",
            "black>=21.0",
            "bandit>=1.7.0",
            "reportlab>=3.6.0",  # For tests
        ],
    },
    entry_points={
        "console_scripts": [
            "dmv-convert=dmv_converter.cli:main",
        ],
    },
)
