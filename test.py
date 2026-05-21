# ecommerce_test.py
# Simple E-Commerce Website Testing using Selenium + PyTest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest
import time


# ---------------------------
# Setup Browser
# ---------------------------
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")
    yield driver
    driver.quit()


# ---------------------------
# Test Data
# ---------------------------
USERNAME = "standard_user"
PASSWORD = "secret_sauce"


# ---------------------------
# Login Function
# ---------------------------
def login(driver):
    driver.find_element(By.ID, "user-name").send_keys(USERNAME)
    driver.find_element(By.ID, "password").send_keys(PASSWORD)
    driver.find_element(By.ID, "login-button").click()


# ---------------------------
# Test Case 1 - Login Test
# ---------------------------
def test_login(driver):

    login(driver)

    inventory_text = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "title"))
    ).text

    assert inventory_text == "Products"
    print("Login Test Passed")


# ---------------------------
# Test Case 2 - Add Product to Cart
# ---------------------------
def test_add_to_cart(driver):

    login(driver)

    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

    cart_badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text

    assert cart_badge == "1"
    print("Add to Cart Test Passed")


# ---------------------------
# Test Case 3 - Remove Product from Cart
# ---------------------------
def test_remove_from_cart(driver):

    login(driver)

    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.ID, "remove-sauce-labs-backpack").click()

    cart_items = driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")

    assert len(cart_items) == 0
    print("Remove from Cart Test Passed")


# ---------------------------
# Test Case 4 - Product Details Test
# ---------------------------
def test_product_details(driver):

    login(driver)

    product_name = driver.find_element(By.CLASS_NAME, "inventory_item_name").text

    assert product_name != ""
    print("Product Details Test Passed")


# ---------------------------
# Test Case 5 - Logout Test
# ---------------------------
# ---------------------------
# Test Case 5 - Logout Test
# ---------------------------
def test_logout(driver):

    login(driver)

    # Open menu
    driver.find_element(By.ID, "react-burger-menu-btn").click()

    # Click logout
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))
    ).click()

    # Wait until login button appears again
    login_button = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "login-button"))
    )

    assert login_button.is_displayed()
    print("Logout Test Passed")