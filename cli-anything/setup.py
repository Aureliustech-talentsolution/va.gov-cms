"""Setup configuration for the VA.gov CMS CLI tool."""

from setuptools import setup, find_packages

setup(
    name="vacms-cli",
    version="1.0.0",
    description="Agent-controllable CLI for VA.gov Content Management System",
    long_description=open("README.md").read() if __import__("os").path.exists("README.md") else "",
    long_description_content_type="text/markdown",
    author="VA.gov CMS Team",
    license="GPL-2.0+",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "click>=8.0",
    ],
    entry_points={
        "console_scripts": [
            "vacms=vacms_cli.cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: Console",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: GNU General Public License v2 or later (GPLv2+)",
        "Programming Language :: Python :: 3",
        "Topic :: Software Development :: Build Tools",
    ],
)
