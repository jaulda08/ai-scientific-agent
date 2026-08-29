from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="ai-scientific-agent",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Una biblioteca completa de agentes de IA para investigación científica",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/jaulda08/ai-scientific-agent",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering",
    ],
    python_requires=">=3.9",
    install_requires=[
        "requests>=2.31.0",
        "numpy>=1.24.3",
        "pandas>=2.0.3",
        "scipy>=1.11.0",
        "scikit-learn>=1.3.0",
        "openai>=0.27.8",
        "langchain>=0.0.270",
        "fastapi>=0.103.0",
        "uvicorn>=0.23.2",
        "pydantic>=2.0.3",
        "python-dotenv>=1.0.0",
        "loguru>=0.7.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-cov>=4.1.0",
            "black>=23.7.0",
            "flake8>=6.0.0",
            "mypy>=1.4.1",
        ],
    },
)
