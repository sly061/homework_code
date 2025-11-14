from selenium import webdriver
from selenium.webdriver.edge.service import Service

def test_edge_browser():
    service = Service("msedgedriver.exe")
    driver = webdriver.Edge(service=service)
    
    driver.get("http://127.0.0.1:5000/login")
    assert "登录" in driver.page_source    
    input("浏览器打开了，按回车键关闭...")
    driver.quit()

if __name__ == "__main__":
    test_edge_browser()
