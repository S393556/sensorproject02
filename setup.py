from setuptools import find_packages, setup
from typing import List  # Correct capitalization

# Function to read requirements from a file
def get_requirements(file_path: str) -> List[str]:
    requirements = []
    with open(file_path) as file_obj:
        requirements = file_obj.readlines()  # Use readlines(), not read_lines()
        requirements = [req.strip() for req in requirements]  # strip() removes \n
    return requirements

setup(
    name='fault_detection',  # Use underscores instead of spaces
    version='0.0.1',  # Use = and quotes
    author='Sonu Kumar Jha',
    author_email='sonudon748596@gmail.com', 
    install_requires=get_requirements('requirements.txt'), 
    packages=find_packages()
)