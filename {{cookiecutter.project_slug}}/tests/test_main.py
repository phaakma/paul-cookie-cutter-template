from {{ cookiecutter.package_name }} import main


def test_main_returns_string():
    result = main()
    assert isinstance(result, str)
    assert "{{ cookiecutter.project_name }}" in result
