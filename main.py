"""
Author: Mohammed Aeraf Khan
Date: October 28th 2025

The following code runs the Four Seasons application on my personal device.
Finally, it validates if the property in Miami has Spa, Dining and Fitness-center.

"""
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DriverUtils:
    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    # Wait for element and click
    def click(self, by, locator):
        element = self.wait.until(EC.element_to_be_clickable((by, locator)))
        element.click()
        return element

    # Wait for element and type text
    def type(self, by, locator, text):
        element = self.wait.until(EC.presence_of_element_located((by, locator)))
        element.clear()
        element.send_keys(text)
        return element

    # Wait for element presence
    def wait_for(self, by, locator):
        return self.wait.until(EC.presence_of_element_located((by, locator)))

    # scroll to element until present
    def scroll_to_element(self, by, locator, max_swipes=5):
        for _ in range(max_swipes):
            try:
                element = self.wait.until(EC.presence_of_element_located((by, locator)))
                if element.is_displayed():
                    return element.text.strip()
            except:
                self._swipe_up()
        raise Exception(f"Element {locator} not found after scrolling")

    # helper function for scroll_to_element
    def _swipe_up(self):
        size = self.driver.get_window_size()
        start_y = int(size["height"] * 0.8)
        end_y = int(size["height"] * 0.3)
        x = int(size["width"] / 2)
        self.driver.swipe(x, start_y, x, end_y, 800)

    def is_element_present(self, by, locator):
        try:
            element = self.wait.until(EC.presence_of_element_located((by, locator)))
            return element.is_displayed()
        except:
            return False

# Appium Desired Capabilities
caps = {
    "platformName": "Android",
    "platformVersion": "16",
    "deviceName": "R3CXA0EGXYD",
    "automationName": "UiAutomator2",
    "appPackage": "com.fourseasons.mobileapp",
    "appActivity": "com.fourseasons.mobile.activities.LaunchActivity",
    "newCommandTimeout": 300
}

options = UiAutomator2Options().load_capabilities(caps)
driver = webdriver.Remote("http://127.0.0.1:4723", options=options)

print("Four Seasons app launched successfully!")

utils = DriverUtils(driver)

try:
    # click accept for End User License Agreement
    utils.click(AppiumBy.ID, "com.fourseasons.mobileapp:id/eulaAccept")

    # click on close to close the menu tip
    utils.click(AppiumBy.XPATH, "//androidx.compose.ui.platform.ComposeView/android.view.View/android.view.View[2]/android.view.View/android.widget.Button")

    # click on discover
    utils.click(AppiumBy.XPATH,"//androidx.compose.ui.platform.ComposeView/android.view.View/android.view.View[1]/android.view.View[3]/android.widget.Button")

    # click on search bar
    utils.click(AppiumBy.XPATH, '//androidx.recyclerview.widget.RecyclerView[@resource-id="com.fourseasons.mobileapp:id/searchHomeRecyclerView"]/android.widget.LinearLayout[2]/android.widget.RelativeLayout/android.widget.ImageView')

    # search for miami
    utils.type(AppiumBy.ID, "com.fourseasons.mobileapp:id/search_src_text", "Miami")

    # click on option that contains surf
    utils.click(AppiumBy.XPATH, '//android.widget.TextView[@resource-id="com.fourseasons.mobileapp:id/propertySearchItemPropertyName" and @text="THE SURF CLUB, MIAMI BEACHES, FLORIDA"]')

    # scroll to property info
    utils.scroll_to_element(AppiumBy.ID, "com.fourseasons.mobileapp:id/buttonText")

    # click on property info
    utils.click(AppiumBy.ID, "com.fourseasons.mobileapp:id/buttonText")

    # check if required services are available
    spa_present = utils.is_element_present(AppiumBy.XPATH,'//android.widget.TextView[@resource-id="com.fourseasons.mobileapp:id/itemCareFindServicePreviewItemTitle" and @text="SPA"]')
    dining_present = utils.is_element_present(AppiumBy.XPATH,'//android.widget.TextView[@resource-id="com.fourseasons.mobileapp:id/itemCareFindServicePreviewItemTitle" and @text="DINING"]')
    fitness_present = utils.is_element_present(AppiumBy.XPATH,'//android.widget.TextView[@resource-id="com.fourseasons.mobileapp:id/itemCareFindServicePreviewItemTitle" and @text="FITNESS CENTRE"]')

    assert spa_present, "SPA not found!"
    assert dining_present, "DINING not found!"
    assert fitness_present, "FITNESS CENTRE not found!"

    print("Completed")
except Exception as e:
    print("Could not perform actions:", e)

driver.quit()
