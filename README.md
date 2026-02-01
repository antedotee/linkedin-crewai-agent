


## Overview

This project is a **CrewAI-based pipeline** that generates LinkedIn posts by combining profile scraping, web research, and style-matched content creation. The crew is defined in [agents.py](agents.py) and orchestrated via [main.py](main.py).

**Crew members:**

1. **Profile Scraper** — Uses a [Selenium-based tool](tools/linkedin.py) to fetch recent posts from a LinkedIn profile. These posts are used as style references for the writer agent. Requires credentials in `.env` (see [.env.example](.env.example)).

2. **Web Researcher** — Pulls in up-to-date information on a configurable topic (e.g. model comparisons, product launches). Uses scraping and search tools so the final post is factually grounded.

3. **Post Writer** — Consumes outputs from the scraper and researcher to produce a single, on-topic LinkedIn post that matches the tone and style of the scraped posts.

<p align="center">
    <img alt="architecture" src="img/architecture.png" width=400 />
</p>

## Setup

Install dependencies:

```shell
pip install -r requirements.txt
```

Ensure `.env` is populated with the required keys (see `.env.example`). To change the post topic, update the agent goals and task descriptions in `agents.py` and `tasks.py`.

## Run

```shell
python3 main.py
```

The crew runs the pipeline and prints the generated post. Use `run_tool.py` to test the LinkedIn scraper in isolation.
