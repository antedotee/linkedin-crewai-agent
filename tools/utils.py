"""
Helpers for parsing LinkedIn activity HTML and extracting post text.
"""
from bs4 import BeautifulSoup


def parse_html_content(page_source: str):
    """
    Parse LinkedIn profile activity HTML into a list of post containers.
    Filters to activity-type updates only.

    Args:
        page_source: Raw HTML from the profile activity page.

    Returns:
        List of BeautifulSoup elements for each post container.
    """
    linkedin_soup = BeautifulSoup(page_source.encode("utf-8"), "lxml")
    containers = linkedin_soup.find_all("div", {"class": "feed-shared-update-v2"})
    containers = [c for c in containers if "activity" in c.get("data-urn", "")]
    return containers


def get_post_content(container, selector, attributes):
    """
    Extract text from a post container using the given selector and attributes.

    Args:
        container: Parent BeautifulSoup element.
        selector: Tag name to search for.
        attributes: Dict of attributes to match.

    Returns:
        Stripped text or empty string if not found.
    """
    try:
        element = container.find(selector, attributes)
        if element:
            return element.text.strip()
    except Exception as e:
        print(e)
    return ""


def get_linkedin_posts(page_source: str):
    """Return a list of post body strings from LinkedIn activity page HTML."""
    containers = parse_html_content(page_source)
    posts = []
    for container in containers:
        post_content = get_post_content(container, "div", {"class": "update-components-text"})
        posts.append(post_content)
    return posts
