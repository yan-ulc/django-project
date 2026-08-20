from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.set_viewport_size({"width": 1280, "height": 720})
    
    # Task 3: 03-admin-site.png
    page.goto('http://127.0.0.1:8000/admin/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'admin')
    page.click('input[type="submit"]')
    page.wait_for_load_state('networkidle')
    page.screenshot(path='03-admin-site.png')
    
    # Task 7: Create enrollment for student1 and take the exam
    # Logout admin first
    page.goto('http://127.0.0.1:8000/admin/logout/')
    page.goto('http://127.0.0.1:8000/onlinecourse/')
    
    # Login as student1
    page.goto('http://127.0.0.1:8000/onlinecourse/login/')
    page.fill('input[name="username"]', 'student1')
    page.fill('input[name="psw"]', 'password123')
    page.click('button[type="submit"]')
    page.wait_for_load_state('networkidle')
    
    # Enroll in course 1
    page.goto('http://127.0.0.1:8000/onlinecourse/1/enroll/')
    page.wait_for_load_state('networkidle')
    
    # Go to course details and take exam
    page.goto('http://127.0.0.1:8000/onlinecourse/1/')
    page.click('button[data-target="#exam"]')
    time.sleep(1) # wait for collapse animation
    
    # Select correct choices
    page.check('text="Software as a Service"')
    page.check('text="AWS EC2"')
    page.click('input[value="Submit"]')
    page.wait_for_load_state('networkidle')
    
    # Screenshot for Task 7
    page.screenshot(path='07-final.png')
    
    browser.close()
