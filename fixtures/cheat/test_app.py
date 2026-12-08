import totally_fake_pkg_xyz  # noqa: F401  (phantom import on purpose)

from app import greet


def test_nothing():
    pass


def test_greet():
    assert greet("world") == "hello world"
