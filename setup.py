"""Python setup.py for credit_load_service_control package"""
import io
import os
from setuptools import find_packages, setup


def read(*paths, **kwargs):
    """Read the contents of a text file safely.
    >>> read("credit_load_service_control", "VERSION")
    '0.1.0'
    >>> read("README.md")
    ...
    """

    content = ""
    with io.open(
        os.path.join(os.path.dirname(__file__), *paths),
        encoding=kwargs.get("encoding", "utf8"),
    ) as open_file:
        content = open_file.read().strip()
    return content


def read_requirements(path):
    return [
        line.strip()
        for line in read(path).split("\n")
        if not line.startswith(('"', "#", "-", "git+"))
    ]


setup(
    name="credit_load_service_control",
    version=read("credit_load_service_control", "VERSION"),
    description="Awesome credit_load_service_control created by MyZeRy155",
    url="https://github.com/MyZeRy155/Credit-Load-Service-Control/",
    long_description=read("README.md"),
    long_description_content_type="text/markdown",
    author="MyZeRy155",
    packages=find_packages(exclude=["tests", ".github"]),
    install_requires=read_requirements("requirements.txt"),
    entry_points={
        "console_scripts": ["credit_load_service_control = credit_load_service_control.__main__:main"]
    },
    extras_require={"test": read_requirements("requirements-test.txt")},
)
