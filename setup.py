from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="location-finder",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A Python library for geocoding, mapping, and route finding",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/location-finder",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Developers",
        "Topic :: Scientific/Engineering :: GIS",
    ],
    python_requires=">=3.8",
    install_requires=[
        "folium>=0.12.1",
        "geocoder>=1.38.1",
        "geopy>=2.2.0",
        "osmnx>=1.5.2",
        "networkx>=2.6",
    ],
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-cov>=2.12.0",
            "black>=21.0",
            "flake8>=3.9",
        ],
    },
)
