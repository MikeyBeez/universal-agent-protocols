"""Setup configuration for Universal Agent Protocols."""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="universal-agent-protocols",
    version="0.1.0",
    author="Michael Bonsignore",
    author_email="mbonsign@medium.com",
    description="A function-calling standard for LLM agent interoperability",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/MikeyBeez/universal-agent-protocols",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: Apache Software License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    python_requires=">=3.10",
    install_requires=[
        "torch>=2.1.0",
        "transformers>=4.35.0",
        "datasets>=2.14.0",
        "anthropic>=0.7.0",
        "openai>=1.3.0",
        "pandas>=2.0.0",
        "numpy>=1.24.0",
        "scikit-learn>=1.3.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
            "mypy>=1.5.0",
        ],
    },
)
