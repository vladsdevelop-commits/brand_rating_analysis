from setuptools import setup, find_packages

setup(
    name="brand-analysis",
    version="0.1.0",
    packages=find_packages(where="."),
    package_dir={"": "."},
    install_requires=[
        "tabulate>=0.8.0",
    ],
    entry_points={
        "console_scripts": [
            "brand-analysis=src.cli:main",
        ],
    },
    python_requires=">=3.7",
)
