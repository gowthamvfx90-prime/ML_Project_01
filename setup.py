from setuptools import find_packages,setup
from typing import List
hypen_line_dot= '-e .'
def get_requirments(file_path:str)->List[str]:
    '''
        This function get all the lines in requirments.txt
    '''
    with open(file_path) as file_obj:
        requirments= file_obj.readlines()
        requirments = [req.replace("\n","")for req in requirments]

        if hypen_line_dot in requirments:
            requirments.remove(hypen_line_dot)
    return requirments


setup(
    name='ML_project',
    version='0.0.1',
    author='Gowtham Subramanian',
    author_email='gowthamvfx90@gmail.com',
    packages=find_packages(),
    install_requires=get_requirments('requirments.txt')
)