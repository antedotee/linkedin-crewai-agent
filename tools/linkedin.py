"""
LinkedIn profile scraper: logs in via Selenium, loads activity page, extracts post text.
"""
import os
import time

from crewai_tools import tool
from selenium import webdriver
from selenium.webdriver.common.keys import Keys

from tools.utils import get_linkedin_posts


class LinkedinToolException(Exception):
    def __init__(self):
        super().__init__("LINKEDIN_EMAIL and LINKEDIN_PASSWORD must be set in the environment.")


def scrape_linkedin_posts_fn() -> str:
    """Fetch recent post text from the configured LinkedIn profile."""
    linkedin_username = os.environ.get("LINKEDIN_EMAIL")
    linkedin_password = os.environ.get("LINKEDIN_PASSWORD")
    linkedin_profile_name = os.environ.get("LINKEDIN_PROFILE_NAME")

    if not (linkedin_username and linkedin_password):
        raise LinkedinToolException()

    browser = webdriver.Chrome()
    browser.get("https://www.linkedin.com/login")

    username_input = browser.find_element("id", "username")
    password_input = browser.find_element("id", "password")
    username_input.send_keys(linkedin_username)
    password_input.send_keys(linkedin_password)
    password_input.send_keys(Keys.RETURN)

    time.sleep(3)

    browser.get(f"https://www.linkedin.com/in/{linkedin_profile_name}/recent-activity/all/")

    for _ in range(2):
        browser.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)

    posts = get_linkedin_posts(browser.page_source)
    browser.quit()

    # Limit to two posts for style extraction.
    return str(posts[:2])


@tool("ScrapeLinkedinPosts")
def scrape_linkedin_posts_tool() -> str:
    """CrewAI tool: scrape recent posts from the configured LinkedIn profile."""
    return scrape_linkedin_posts_fn()
