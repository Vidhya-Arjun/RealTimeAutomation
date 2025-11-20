from Login_page import *

def test_tilte_validation():
    assert title == "Swag Labs", "Incorrect title"
def test_currenturl_validation():
    assert current_url == "https://www.saucedemo.com", "Incorrect url"
def test_dashboard_validation():
    assert dashboardurl == "https://www.saucedemo.com/inventory.html", "Incorrect url"
