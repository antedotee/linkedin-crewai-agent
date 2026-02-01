"""
Task definitions for the LinkedIn CrewAI pipeline: scrape profile, research topic, create post.
"""
from crewai import Task
from textwrap import dedent

from agents import linkedin_scraper_agent, web_researcher_agent, doppelganger_agent

scrape_linkedin_task = Task(
    description=dedent("Scrape a LinkedIn profile and collect recent posts from it."),
    expected_output=dedent("A list of recent LinkedIn post texts from the target profile."),
    agent=linkedin_scraper_agent,
)

web_research_task = Task(
    description=dedent(
        "Gather accurate, useful information from the web about how Llama 2 and Llama 3 compare."
    ),
    expected_output=dedent(
        "A concise summary of high-quality information comparing Llama 2 and Llama 3."
    ),
    agent=web_researcher_agent,
)

create_linkedin_post_task = Task(
    description=dedent(
        "Using the scraped posts as style reference and the research as content reference, "
        "write one LinkedIn post that compares Llama 2 and Llama 3 in the same voice as the "
        "scraped posts."
    ),
    expected_output=dedent(
        "One polished LinkedIn post comparing Llama 2 and Llama 3, in the style of the "
        "scraped posts. Ready to paste (no meta-commentary)."
    ),
    agent=doppelganger_agent,
)

create_linkedin_post_task.context = [scrape_linkedin_task, web_research_task]
