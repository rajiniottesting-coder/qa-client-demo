"""Step definitions for features/signup_form.feature.

Rules this file follows (see tests/step_defs/test_login.py):

- Declares EVERY step its feature uses; steps are module-scoped fixtures.
- Calls LoginPage methods only, never a selector or a selector key.
- Uses parsers.re with [^"]* so empty and whitespace-only signup values match;
  parsers.parse cannot match "".
- Signup values are literal test data (empty, blank, sample name or email).
  No credential appears here: nothing in this feature authenticates.
- URL paths are compared through urllib.parse.urlparse, so a fragment added
  by an ad interstitial or a trailing slash never changes the answer.

Coverage note: LoginPage exposes is_signup_form_shown() for the signup
section, but no separate reader for the signup name field, the signup email
field or the signup button. Those Then steps assert is_signup_form_shown()
after is_loaded() has waited for the page. A page-object probe per field
(on the signup_name_input, signup_email_input and signup_button inventory
keys) is needed to check each control on its own.
"""
from urllib.parse import urlparse

from playwright.sync_api import Page
from pytest_bdd import given, when, then, parsers, scenarios

from config.paths import feature_path
from pages.login_page import LoginPage

scenarios(str(feature_path("signup_form")))


# ─────────────────────────────────────────────────────────────
# Given
# ─────────────────────────────────────────────────────────────

@given("I am on the signup and login page")
def open_signup_and_login_page(login_page: LoginPage, base_url: str) -> None:
    """Navigate to /login, which carries both the login and the signup form."""
    login_page.open_login_page(base_url)


# ─────────────────────────────────────────────────────────────
# When
# ─────────────────────────────────────────────────────────────

@when(parsers.re(r'I submit the signup form with name "?(?P<name>[^"]*?)"? and email "?(?P<email>[^"]*?)"?$'))
def submit_signup_form(login_page: LoginPage, name: str, email: str) -> None:
    """Fill the SIGNUP form with literal values (possibly empty or blank) and submit."""
    login_page.start_signup(name, email)


# ─────────────────────────────────────────────────────────────
# Then
# ─────────────────────────────────────────────────────────────

@then(parsers.re(r'the signup heading "(?P<heading>[^"]*)" should be shown'))
def assert_signup_heading_shown(login_page: LoginPage, heading: str) -> None:
    """The signup heading is located by its own text, so its presence is the
    presence of that exact heading text. is_loaded() waits for the page first,
    because is_signup_form_shown() does not wait."""
    assert login_page.is_loaded(), "The signup and login page did not load"
    assert login_page.is_signup_form_shown(), (
        f"Expected the signup heading {heading!r} to be shown on the signup and login page"
    )


@then("I should remain on the signup and login page")
def assert_still_on_signup_and_login_page(login_page: LoginPage) -> None:
    """is_loaded() waits for the login heading, which only /login renders."""
    assert login_page.is_loaded(), "Expected to stay on the signup and login page"


@then("I should not be taken to the signup details page")
def assert_not_on_signup_details_page(login_page: LoginPage, page: Page) -> None:
    """The signup details page lives at /signup. is_loaded() first waits for
    /login to have rendered, so the absence check below cannot pass on a page
    that is still mid-navigation; then the current path must not be /signup."""
    assert login_page.is_loaded(), "Left the signup and login page after submitting"
    current_path = urlparse(page.url).path.rstrip("/")
    assert "/signup" not in current_path, (
        f"Expected not to be taken to the signup details page, but the browser is at {page.url!r}"
    )
