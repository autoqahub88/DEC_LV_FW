import pytest

from examples.oop_concepts import (
    ExampleLoginPage,
    ExamplePage,
    ExampleUsersPage,
    navigate_to,
)


class FakeLocator:
    def __init__(self):
        self.filled_value = None

    def fill(self, value):
        self.filled_value = value


class FakePage:
    def __init__(self):
        self.url = "about:blank"
        self.visited_urls = []
        self.locators = {}

    def goto(self, url):
        self.url = url
        self.visited_urls.append(url)

    def locator(self, selector):
        return self.locators.setdefault(selector, FakeLocator())


def test_abstract_page_cannot_be_instantiated():
    with pytest.raises(TypeError):
        ExamplePage(FakePage(), "https://example.test")


@pytest.mark.parametrize(
    ("page_object_type", "expected_url"),
    [
        (ExampleLoginPage, "https://example.test/login"),
        (ExampleUsersPage, "https://example.test/users"),
    ],
)
def test_polymorphic_navigation_uses_concrete_page_route(page_object_type, expected_url):
    page = FakePage()
    page_object = page_object_type(page, "https://example.test/")

    navigate_to(page_object)

    assert page.visited_urls == [expected_url]
    assert page_object.current_url == expected_url


def test_login_page_encapsulates_selectors_and_fills_credentials():
    page = FakePage()
    login_page = ExampleLoginPage(page, "https://example.test")

    login_page.enter_credentials("alice", "sample-password")

    assert page.locators["input[name='username']"].filled_value == "alice"
    assert page.locators["input[name='pwd']"].filled_value == "sample-password"
    assert not hasattr(login_page, "__username_selector")


def test_addition():
    a = 10
    b = 10
    c = a + b
    print(c)
    #
