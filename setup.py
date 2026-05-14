"""deploy-kit package setup."""

from setuptools import setup, find_packages

from deploy_kit import __version__

with open("README.md", encoding="utf-8") as f:
    long_description = f.read()

with open("requirements.txt", encoding="utf-8") as f:
    requirements = [line.strip() for line in f if line.strip() and not line.startswith("#")]

setup(
    name="deploy-kit",
    version=__version__,
    author="Altitudz",
    description="Zero to deployed in 5 minutes. CI/CD, Docker, Railway — all preconfigured.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Altitudz/deploy-kit",
    packages=find_packages(),
    include_package_data=True,
    package_data={
        "": ["templates/*"],
    },
    python_requires=">=3.10",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "deploy-kit=deploy_kit.main:cli",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Build Tools",
    ],
)
