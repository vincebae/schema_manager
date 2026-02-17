from schema.main import greet, main


def test_greet_default():
    assert greet() == "Hello, World!"


def test_greet_with_name():
    assert greet("Python") == "Hello, Python!"


def test_main_prints_hello(capsys):
    main()
    captured = capsys.readouterr()
    assert captured.out == "Hello, World!\n"
