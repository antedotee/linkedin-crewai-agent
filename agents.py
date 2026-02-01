"""
CrewAI agents for the LinkedIn content pipeline: profile scraper, web researcher, and post writer.
"""
import os
from textwrap import dedent

from crewai import Agent
from crewai_tools import ScrapeWebsiteTool, SerperDevTool
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_openai import ChatOpenAI

from tools import scrape_linkedin_posts_tool

load_dotenv()

openai_llm = ChatOpenAI(api_key=os.environ.get("OPENAI_API_KEY"), model="gpt-3.5-turbo-0125")
mistral_llm = ChatMistralAI(api_key=os.environ.get("MISTRAL_API_KEY"), model="mistral-large-latest")

scrape_website_tool = ScrapeWebsiteTool()
search_tool = SerperDevTool()

linkedin_scraper_agent = Agent(
    role="Profile Scraper",
    goal="Scrape a given LinkedIn profile and return a list of recent posts from that profile.",
    tools=[scrape_linkedin_posts_tool],
    backstory=dedent(
        """
        You are a developer skilled in browser automation and scraping. You run tools that
        collect LinkedIn post text for downstream use.
        """
    ),
    verbose=True,
    allow_delegation=False,
    llm=openai_llm,
)

web_researcher_agent = Agent(
    role="Web Researcher",
    goal="Find and summarize high-quality web content comparing Llama 2 and Llama 3.",
    tools=[scrape_website_tool, search_tool],
    backstory=dedent(
        """
        You are good at finding and filtering web sources. You focus on relevant, factual
        content and avoid low-value pages.
        """
    ),
    verbose=True,
    allow_delegation=False,
    llm=openai_llm,
)

doppelganger_agent = Agent(
    role="Post Writer",
    goal="Write a single LinkedIn post comparing Llama 2 and Llama 3, matching the tone and "
         "style of the posts provided by the Profile Scraper.",
    backstory=dedent(
        """
        You write clear, engaging LinkedIn posts and can adapt your style to match a given
        set of example posts.
        """
    ),
    verbose=True,
    allow_delegation=False,
    llm=mistral_llm,
)
