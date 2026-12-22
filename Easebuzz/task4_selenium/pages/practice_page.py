"""Page object for https://rahulshettyacademy.com/AutomationPractice/"""
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from .base_page import BasePage


class PracticePage(BasePage):
    RADIO = (By.CSS_SELECTOR, "input.radioButton[value='{}']")
    AUTOCOMPLETE = (By.ID, "autocomplete")
    SUGGESTIONS = (By.CSS_SELECTOR, "li.ui-menu-item div")
    DROPDOWN = (By.ID, "dropdown-class-example")
    CHECKBOX = (By.ID, "checkBoxOption{}")
    NAME_INPUT = (By.ID, "name")
    ALERT_BUTTON = (By.ID, "alertbtn")
    CONFIRM_BUTTON = (By.ID, "confirmbtn")
    HIDE_BUTTON = (By.ID, "hide-textbox")
    SHOW_BUTTON = (By.ID, "show-textbox")
    DISPLAYED_TEXT = (By.ID, "displayed-text")
    COURSE_ROWS = (By.CSS_SELECTOR, "table[name='courses'] tr:not(:first-child)")
    MOUSE_HOVER = (By.ID, "mousehover")
    HOVER_TOP_LINK = (By.LINK_TEXT, "Top")

    # Radio buttons
    def select_radio(self, value):
        locator = (self.RADIO[0], self.RADIO[1].format(value))
        self.click(locator)
        return self.find(locator).is_selected()

    # Autocomplete
    def choose_country(self, typed, country):
        self.type(self.AUTOCOMPLETE, typed)
        for option in self.find_all(self.SUGGESTIONS):
            if option.text == country:
                option.click()
                break
        return self.find(self.AUTOCOMPLETE).get_attribute("value")

    # Dropdown
    def select_dropdown(self, visible_text):
        dropdown = Select(self.find(self.DROPDOWN))
        dropdown.select_by_visible_text(visible_text)
        return dropdown.first_selected_option.text

    # Checkboxes
    def toggle_checkbox(self, number):
        locator = (self.CHECKBOX[0], self.CHECKBOX[1].format(number))
        self.click(locator)
        return self.find(locator).is_selected()

    # Alerts
    def open_alert(self, name, confirm=False):
        self.type(self.NAME_INPUT, name)
        self.click(self.CONFIRM_BUTTON if confirm else self.ALERT_BUTTON)
        return self.wait.until(EC.alert_is_present())

    # Hide / show textbox
    def hide_textbox(self):
        self.click(self.HIDE_BUTTON)
        return self.wait.until(EC.invisibility_of_element_located(self.DISPLAYED_TEXT))

    def show_textbox(self):
        self.click(self.SHOW_BUTTON)
        return self.find(self.DISPLAYED_TEXT).is_displayed()

    # Web table
    def course_prices(self):
        rows = self.find_all(self.COURSE_ROWS)
        return [int(row.find_elements(By.TAG_NAME, "td")[2].text) for row in rows]

    # Mouse hover
    def hover_and_click_top(self):
        menu = self.find(self.MOUSE_HOVER)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", menu)
        ActionChains(self.driver).move_to_element(menu).perform()
        self.click(self.HOVER_TOP_LINK)
        return self.driver.current_url
