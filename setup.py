from setuptools import setup, find_packages

setup(
    name="networkscan",
    version="0.1.0",
    packages=find_packages(),
    install_requires=["python3-nmap", "python-nmap", "requests"],
    entry_points={
        "console_scripts": [
            "networkscan=networkscan.cli:main",
        ],
    },
    python_requires=">=3.6",
)