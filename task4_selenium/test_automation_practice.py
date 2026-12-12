"""Task 4: Selenium + pytest tests for the Automation Practice page."""
import pytest

pytestmark = pytest.mark.ui


@pytest.mark.parametrize("value", ["radio1", "radio2", "radio3"])
def test_radio_button(practice_page, value):
    assert practice_page.select_radio(value)


def test_autocomplete(practice_page):
    assert practice_page.choose_country("Ind", "India") == "India"


@pytest.mark.parametrize("option", ["Option1", "Option2", "Option3"])
def test_dropdown(practice_page, option):
    assert practice_page.select_dropdown(option) == option


def test_checkbox(practice_page):
    assert practice_page.toggle_checkbox(1) is True       # tick
    assert practice_page.toggle_checkbox(1) is False      # untick


def test_alert(practice_page):
    alert = practice_page.open_alert("Ashvini")
    assert "Ashvini" in alert.text
    alert.accept()


def test_confirm_dismiss(practice_page):
    alert = practice_page.open_alert("Ashvini", confirm=True)
    assert "Are you sure you want to confirm?" in alert.text
    alert.dismiss()


def test_hide_show_textbox(practice_page):
    assert practice_page.hide_textbox()
    assert practice_page.show_textbox()


def test_web_table(practice_page):
    prices = practice_page.course_prices()
    assert len(prices) == 10
    assert all(price >= 0 for price in prices)


def test_mouse_hover_top(practice_page):
    assert practice_page.hover_and_click_top().endswith("#top")
