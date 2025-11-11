from setuptools import setup, find_packages

# Read dependencies from the requirements.txt file
with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    # Basic package information
    name="ai_saas_platform",                  # Package/project name
    version="0.1.0",                          # Project version
    author="Your Name",                       # Your name or team name
    description="AI SaaS Platform for model training and API integration",  # Short description
    packages=find_packages(),                 # Automatically find all sub-packages inside the project

    # Dependencies are read directly from requirements.txt
    install_requires=requirements,

    # Minimum Python version required to run the project
    python_requires=">=3.10",

    # Optional metadata (you can add later if publishing)
    license="MIT",
    url="https://github.com/yourusername/ai_saas_platform",  # Optional: project URL
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
