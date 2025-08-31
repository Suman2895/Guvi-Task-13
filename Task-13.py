import pytest
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def driver():
    options= Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    driver.get("https://jqueryui.com/droppable/")
    wait = WebDriverWait(driver, 5)
    wait.until(EC.frame_to_be_available_and_switch_to_it((By.TAG_NAME,"iframe")))
    yield driver
    driver.quit()

def test_drag_and_drop(driver):                             # Positive Test Case:
    source = driver.find_element(By.ID, "draggable")
    target = driver.find_element(By.ID, "droppable")
    output_positive = ActionChains(driver)
    output_positive.drag_and_drop(source, target).perform()
    assert "Dropped" in target.text

def test_drag_and_wrong_drop(driver):                        # Negative Test Case:
    source = driver.find_element(By.ID, "draggable")
    target = driver.find_element(By.ID, "droppable")
    output_negative = ActionChains(driver)
    output_negative.drag_and_drop_by_offset(source, 100, 70).perform()
    assert "Drop here" in target.text