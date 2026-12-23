#!/usr/bin/python
from setuptools import setup, find_packages

setup(
    name='pyf6-security',
    version="0.8.1",
    description='Package provides poller for F6 Threat Intelligence (TI)',
    python_requires='>=3.12',
    install_requires=['requests>=2.25.1', 'urllib3', 'PyYAML>=5.1'],
    packages=find_packages(include=['pyf6_security', 'pyf6_security.*']),
    author='F6-Integration',
    author_email='integration@f6.ru',
    license='MIT',
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url='https://github.com/F6-Security',
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    project_urls={
        "Homepage": "https://github.com/F6-Security",
        "Repository": "https://github.com/F6-Security",
    },
)
