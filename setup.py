from setuptools import find_packages, setup # what for? - for scanning folders 
from typing import List

def get_requirements() -> List[str]:
    """
    This function return list of requirements.

    """
    requirement_list:List[str]=[]
    try:
        with open('requirements.txt','r') as file:
            #Read lines from the file
            lines = file.readlines()
            #Process each line
            for line in lines:
                requirement = line.strip()
                # ignore empty lines and -e .
                if requirement and requirement != '-e .':  
# -e .     : installs the current project in editable mode (linked to source,
#            so changes take effect without reinstall; requires setup.py/pyproject.toml)
                    requirement_list.append(requirement)
    except FileNotFoundError:
        print("requirements.txt was not found")
    return requirement_list

setup(
    name="NetworkSecurity",
    version="0.0.1",
    author="MichauJ",
    author_email="janiszewski.mth@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements()
)



