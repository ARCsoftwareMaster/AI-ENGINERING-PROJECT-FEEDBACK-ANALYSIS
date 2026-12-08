from crewai import Agent, Crew, LLM, Task, Process
from typing import List
from dotenv import load_dotenv
from pydantic import BaseModel,Field
from crewai.project import agent,CrewBase,crew,task
from datetime import datetime
from crewai_tools import SerperDevTool,ScrapeWebsiteTool,DirectoryReadTool,FileWriterTool,FileReadTool

_ = load_dotenv()
llm = LLM(
    model="",
    temperature=0.7
)

class Content(BaseModel):
    content_type: str = Field(..., description="")
    topic: str = Field(..., description="")
    tags: List[str] = Field(..., description="")
    content: str = Field(..., description="")
    target_audience: str = Field(..., description="")

@CrewBase
class TheMarketing():
    """The marketing crew is responsible for creating and executing marketting stratigies, content creation, and"""
    agent_config = 'config/agents.yaml'
    task_config = 'config/tasks.yaml'
    
    @agent
    def head_of_marketing(self) -> Agent:
        return Agent(
            config=self.agent_config['head_of_marketing'],
            tools=[
                SerperDevTool(),
                ScrapeWebsiteTool(),
                DirectoryReadTool('resources/drafts'),
                FileWriterTool(),
                FileReadTool()
            ],
            reasoning=True,
            inject_date=True,
            llm=llm,
            allow_delegation=True,
            max_rpm=3
        )
        
    @agent
    def seo_specialist(self) -> Agent:
            return Agent(
                config=self.agent_config['seo_specialist'],
                tools=[
                    SerperDevTool(),
                    ScrapeWebsiteTool(),
                    DirectoryReadTool('resources/drafts'),
                    FileWriterTool(),
                    FileReadTool()
                ],
                reasoning=True,
                inject_date=True,
                llm=llm,
                allow_delegation=True,
                max_rpm=3
            )
            
    @agent
    def content_writer_blogs(self) -> Agent:
            return Agent(
                config=self.agent_config['content_writer_blogs'],
                tools=[
                    SerperDevTool(),
                    ScrapeWebsiteTool(),
                    DirectoryReadTool('resources/drafts'),
                    FileWriterTool(),
                    FileReadTool()
                ],
                reasoning=True,
                inject_date=True,
                llm=llm,
                allow_delegation=True,
                max_rpm=3
            )
            
    @agent
    def content_creator_marketing(self) -> Agent:
            return Agent(
                config=self.agent_config['content_creator_marketing'],
                tools=[
                    SerperDevTool(),
                    ScrapeWebsiteTool(),
                    DirectoryReadTool('resources/drafts'),
                    FileWriterTool(),
                    FileReadTool()
                ],
                reasoning=True,
                inject_date=True,
                llm=llm,
                allow_delegation=True,
                max_iter=30,
                max_rpm=3
            )
            
    @task
    def create_content_calendar(self) -> Task:
        return Task(
            config=self.task_config['create_content_calendar'],
            agent=self.content_writer_social_media()
        )
      
    @task  
    def prepare_post_drafts(self) -> Task:
            return Task(
                config=self.task_config[' prepare_post_drafts'],
                agent=self.content_writer_social_media(),
                output_json=Content
            )
            
    @task      
    def seo_optimization(self) -> Task:
            return Task(
                config=self.task_config['seo_optimization'],
                agent=self.content_writer_social_media(),
                output_json=Content
            )
            
    def prepare_scripts_for_reels(self) -> Task:
            return Task(
                config=self.task_config['prepare_scripts_for_reels'],
                agent=self.content_writer_social_media(),
                output_json=Content
            )
            
    @crew 
    def markettingcrew(self) -> Crew:
        """Creates the Marketing Crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
            planning=True,
            planning_llm=llm,
            max_rpm=3
        )
        
if __name__ == "__main__":
    
    inputs = {
        "product_name":"AI Powered Excel Automation Tool",
        "target_audience":"Small and Medium Enterprises (SMEs)",
        "product_description":"A tool that automates repetitive tasks in Excel using AI",
        "budget":"Rs. 50,000",
        "current_date": datetime.now().strftime("%Y-%m-%d")
    }
    
    crew = TheMarketing()
    crew.markettingcrew().kickoff(inputs=inputs)
    print("Marketing crew has been succesfully created and run.")
        
  
        
        

