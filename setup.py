from setuptools import setup, find_packages

setup(
    name='mypackage',
    version='0.1.0',
    packages=find_packages(),   
    license='MIT',
    description='A package that provides a function to get the top n items from a list.',
    long_description=open('README.md').read(),
    install_requires=['numpy'],
    url='https://github.com/<username>/mypackage',
    author= 'Omwancha Franklin',
    author_email= 'franklin.omwancha@example.com'
)
