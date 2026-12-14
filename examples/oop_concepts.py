"""Object-oriented examples using the framework's Playwright page objects.

The examples below demonstrate abstraction, encapsulation, inheritance,
polymorphism, and Python properties without changing the existing page objects.
"""

from abc import ABC, abstractmethod


class ExamplePage(ABC):
    """Abstract base for page objects in these examples."""

    def __init__(self, page, base_url):
        self.__page = page
        self.__base_url = base_url.rstrip("/")

    @property
    def page(self):
        """Expose the Playwright page through a read-only property."""
        return self.__page

    @property
    def current_url(self):
        """Return the browser's current URL."""
        return self.__page.url

    @property
    @abstractmethod
    def route(self):
        """The route implemented by the concrete page object."""

    def navigate(self):
        self.__page.goto(f"{self.__base_url}{self.route}")


class ExampleLoginPage(ExamplePage):
    """Login page that keeps its selectors and interaction details private."""

    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.__username_selector = "input[name='username']"
        self.__password_selector = "input[name='pwd']"

    @property
    def route(self):
        return "/login"

    def enter_credentials(self, username, password):
        self.page.locator(self.__username_selector).fill(username)
        self.page.locator(self.__password_selector).fill(password)


class ExampleUsersPage(ExamplePage):
    """Users page reuses the base page behavior with its own route."""

    @property
    def route(self):
        return "/users"


def navigate_to(page_object):
    """Navigate any ExamplePage; the concrete page supplies its own route."""
    page_object.navigate()
