from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

@CrewBase
class StudyCompanion():
    """StudyCompanion crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def intent_recognizer(self) -> Agent:
        return Agent(config=self.agents_config['intent_recognizer'], verbose=True)
        
    @agent
    def topic_generator(self) -> Agent:
        return Agent(config=self.agents_config['topic_generator'], verbose=True, tools=[SerperDevTool()])

    @agent
    def study_content_generator(self) -> Agent:
        return Agent(config=self.agents_config['study_content_generator'], verbose=True, tools=[SerperDevTool()])

    @agent
    def question_generator(self) -> Agent:
        return Agent(config=self.agents_config['question_generator'], verbose=True, tools=[SerperDevTool()])

    # @agent
    # def content_verifier(self) -> Agent:
    #     return Agent(config=self.agents_config['content_verifier'], verbose=True, tools=[SerperDevTool()])

    @task
    def intent_recognizing_task(self) -> Task:
        return Task(config=self.tasks_config['intent_recognizing_task'], output_file='outputs/0_intent_recognizing_task_report.md')
    
    @task
    def topic_generation_task(self) -> Task:
        return Task(config=self.tasks_config['topic_generation_task'], output_file='outputs/1_topic_generation_task_report.md')

    @task
    def study_content_generation_task(self) -> Task:
        return Task(config=self.tasks_config['study_content_generation_task'], output_file='outputs/2_study_content_generation_task_report.md')
        
    @task
    def question_generator_task(self) -> Task:
        return Task(config=self.tasks_config['question_generator_task'], output_file='outputs/3_question_generator_task_report.md')

    # @task
    # def content_verification_task(self) -> Task:
    #     print("Creating Content Verification Task")
    #     return Task(config=self.tasks_config['content_verification_task'], output_file='outputs/4_content_verification_task_report.md')
        
    @crew
    def crew(self) -> Crew:
        """Creates the StudyCompanion crew"""
        
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
