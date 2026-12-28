#!/usr/bin/env python3
import os, setuptools

setup_path = os.path.dirname(__file__)

with open(os.path.join(setup_path, "README.md")) as readme:
    long_description = readme.read()

setuptools.setup(
    name="scielo-kernel",
    version="0.1rc16",
    author="SciELO Dev Team",
    author_email="scielo-dev@googlegroups.com",
    description="Kernel é o componente central da nova arquitetura de sistemas "
    "de informação da Metodologia SciELO. É responsável pela gestão, "
    "preservação e desempenha o papel de fonte autoritativa dos dados de uma "
    "coleção de periódicos científicos.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    license="2-clause BSD",
    packages=setuptools.find_packages(
        exclude=["*.tests", "*.tests.*", "tests.*", "tests", "docs"]
    ),
    include_package_data=False,
    python_requires=">=3.11",
    install_requires=[
        "lxml>=6.1.3,<7",
        "requests>=2.34.2,<3",
        "urllib3>=2.8.1,<3",
        "certifi>=2026.10.18",
        "idna>=3.15,<4",
        "pymongo>=4.20.1,<5",
        "dnspython>=2.9.2,<3",
        "pyramid>=2.0.3,<2.1",
        "WebOb>=1.8.11,<2",
        "cornice>=6.1,<7",
        "cornice_swagger>=1.0.1,<2",
        "colander>=2,<3",
        "python-slugify",
        "scielo-clea>=0.3.0",
        "waitress>=3.0.2,<4",
        "prometheus_client",
        "sentry-sdk>=2.78,<3",
    ],
    classifiers=[
        "Development Status :: 2 - Pre-Alpha",
        "Environment :: Other Environment",
        "License :: OSI Approved :: BSD License",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: Python :: 3 :: Only",
        "Operating System :: OS Independent",
    ],
    entry_points={
        "paste.app_factory": ["main = documentstore.restfulapi:main"],
        "console_scripts": ["kernelctl = documentstore.kernelctl:main"],
    },
)
