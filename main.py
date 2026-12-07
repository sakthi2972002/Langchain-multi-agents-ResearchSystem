# from src.tools.tools import web_search, scrape_url

# r = scrape_url.invoke("https://blog.mean.ceo/latest-ai-announcements-news-july-2026")
# print(r)

from src.pipeline.pipeline import run_research_pipeline

topic = " the impact of AI on the job market 2027"
run_research_pipeline(topic)