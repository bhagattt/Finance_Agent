from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import ScrapeWebsiteTool
from crewai.tools import tool
import os
import requests
from typing import List
from textwrap import dedent
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Configure API keys
gemini_api_key = os.getenv('GOOGLE_API_KEY')
groq_api_key = os.getenv('GROQ_API_KEY') or os.getenv('OPENAI_API_KEY')

# Configure Gemini API if available
if gemini_api_key:
    genai.configure(api_key=gemini_api_key)
    os.environ['GEMINI_API_KEY'] = gemini_api_key

# Set OPENAI_API_KEY and BASE_URL for Groq compatibility (now the primary LLM)
if groq_api_key:
    os.environ['OPENAI_API_KEY'] = groq_api_key
    os.environ['OPENAI_BASE_URL'] = 'https://api.groq.com/openai/v1'

# Custom Perplexity Search Tool
from crewai.tools import BaseTool

class PerplexitySearchTool(BaseTool):
    name: str = "Perplexity Search"
    description: str = "Search using Perplexity Sonar API for Indian stock market information"
    api_key: str = ""
    base_url: str = "https://api.perplexity.ai/chat/completions"

    def __init__(self):
        super().__init__()
        self.api_key = os.getenv("PERPLEXITY_API_KEY", "")

    def _run(self, query: str, max_results: int = 5) -> str:
        """
        Search using Perplexity Sonar API for Indian stock market information.

        Args:
            query: The search query about Indian stocks
            max_results: Maximum number of results (not directly used in API call)

        Returns:
            str: Search results from Perplexity
        """
        if not self.api_key:
            return "Error: PERPLEXITY_API_KEY not found in environment variables"

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        # Enhanced prompt for Indian stock market focus
        enhanced_query = f"Search for: {query}. Focus on Indian stock market (NSE/BSE), provide factual, up-to-date information about Indian companies, indices like Nifty and Sensex."

        payload = {
            "model": "sonar",
            "messages": [
                {
                    "role": "user",
                    "content": enhanced_query
                }
            ],
            "max_tokens": 1000,
            "temperature": 0.2
        }

        try:
            response = requests.post(self.base_url, json=payload, headers=headers)
            response.raise_for_status()
            result = response.json()

            content = result["choices"][0]["message"]["content"]
            return content

        except requests.exceptions.RequestException as e:
            return f"Error searching with Perplexity: {e}"

# Initialize tools
perplexity_tool = PerplexitySearchTool()
scrape_tool = ScrapeWebsiteTool()

@CrewBase
class IndianStockTrackerCrew():
    """Indian Stock Market Tracker Crew"""

    @agent
    def stock_data_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['stock_data_agent'],
            tools=[scrape_tool],
            verbose=True,
            allow_delegation=False,
            llm="openai/llama-3.3-70b-versatile"
        )

    @agent
    def market_news_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['market_news_agent'],
            tools=[perplexity_tool],
            verbose=True,
            allow_delegation=False,
            llm="openai/llama-3.3-70b-versatile"
        )

    @agent
    def analysis_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['analysis_agent'],
            tools=[],
            verbose=True,
            allow_delegation=False,
            llm="openai/llama-3.3-70b-versatile"
        )

    @agent
    def summary_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['summary_agent'],
            tools=[],
            verbose=True,
            allow_delegation=False,
            llm="openai/llama-3.3-70b-versatile"
        )

    @task
    def stock_data_task(self) -> Task:
        return Task(
            config=self.tasks_config['stock_data_task']
        )

    @task
    def market_news_task(self) -> Task:
        return Task(
            config=self.tasks_config['market_news_task']
        )

    @task
    def analysis_task(self) -> Task:
        return Task(
            config=self.tasks_config['analysis_task']
        )

    @task
    def summary_task(self) -> Task:
        return Task(
            config=self.tasks_config['summary_task']
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Indian Stock Tracker crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
            llm="openai/llama-3.1-8b-instant"
        )
