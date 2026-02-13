# {{ cookiecutter.project_name }}

Author: {{ cookiecutter.author_name }}

## Development

This project is designed to run inside an ArcGIS Conda environment.

To enable PyTest to function:

- Install PyTest
- Install your package to your local environment using this command:  

```bash
pip install -e .
```  

You can then run this command from the command line and it will run and call the main() function (assuming you haven't refactored and renamed the entry function).  
```bash
{{ cookiecutter.project_slug }}
```  