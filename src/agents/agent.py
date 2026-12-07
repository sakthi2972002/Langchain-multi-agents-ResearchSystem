from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from src.tools.tools import web_search , scraple_url
from dotenv import load_dotenv


load_dotenv()

llm = ChatOpenAI(model="gpt-5-nano", temperature= 0)

#1st agent :search
def build_search_agent():
    return create_agent(
        model= llm,
        tools = [web_search],
        
    )

#2nd agent : reader
def build_reader_agent():
    return create_agent(
        model= llm,
        tools = [scraple_url],
        
    )

#writer chain

writer_prompt = ChatPromptTemplate.from_messages([

("system", "You are an expert research writer. Write clear, structured and insightful reports."), 
("human", """Write a detailed research report on the topic below.

Topic: {topic}

Research Gathered:

- {research}

Structure the report as:

 - Introduction

 - Key Findings (minimum 3 well-explained points)

 - Conclusion

 - Sources (list all URLs found in the research)

Be detailed, factual and professional."""), 
])

writer_chain = writer_prompt | llm | StrOutputParser()

critic_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a sharp and constructive research critic.
        Your job is to carefully evaluate research reports for:
        1. Factual accuracy
        2. Depth of research
        3. Logical consistency
        4. Quality of evidence and sources
        5. Missing information or important gaps
        6. Clarity and structure
        7. Relevance to the research objective

        Be critical but fair. Do not accept unsupported claims.
        Identify weaknesses and provide specific suggestions
        for improvement."""
    ),
    (
        "human",
        """Review the research report below and evaluate it critically.

        Report:
        {report}

        Provide your review in the following format:

        1. Overall Assessment:
           Give an overall evaluation of the report.

        2. Strengths:
           Identify the strongest parts of the research.

        3. Weaknesses:
           Identify factual errors, unsupported claims,
           missing information, and logical gaps.

        4. Areas for Improvement:
           Explain how the report can be improved.

        5. Suggested Additional Research:
           Mention topics or sources that should be investigated further.

        6. Final Verdict:
           State whether the report is ready or needs further revision.

        Be specific, detailed, and constructive."""
    )
])

critic_chain = critic_prompt | llm | StrOutputParser()

