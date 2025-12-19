from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

@CrewBase
class CreateCrew():
    """CreateCrew crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['pesquisa_de_conteudo'], # type: ignore[index]
            verbose=True
        )

    @agent
    def organizer(self) -> Agent:
        return Agent(
            config=self.agents_config['organizacao_de_topicos'], # type: ignore[index]
            verbose=True
        )

    @agent
    def content_creator(self) -> Agent:
        return Agent(
            config=self.agents_config['criacao_de_apostilas'], # type: ignore[index]
            verbose=True
        )

    @agent
    def evaluator(self) -> Agent:
        return Agent(
            config=self.agents_config['feedback_e_avaliacao'], # type: ignore[index]
            verbose=True
        )

    @agent
    def interactivity_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['integracao_de_recursos_interativos'], # type: ignore[index]
            verbose=True
        )

    @agent
    def version_manager(self) -> Agent:
        return Agent(
            config=self.agents_config['gerenciamento_de_variantes_e_atualizacoes'], # type: ignore[index]
            verbose=True
        )

    @agent
    def planner(self) -> Agent:
        return Agent(
            config=self.agents_config['planejamento_inicial'], # type: ignore[index]
            verbose=True
        )

    @agent
    def system_developer(self) -> Agent:
        return Agent(
            config=self.agents_config['desenvolvimento_da_arquitetura_do_sistema'], # type: ignore[index]
            verbose=True
        )

    @agent
    def implementation_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['implementacao_dos_agentes'], # type: ignore[index]
            verbose=True
        )

    @agent
    def interface_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['interface_de_revisao_e_edicao'], # type: ignore[index]
            verbose=True
        )

    @agent
    def testing_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['testes_e_validacao'], # type: ignore[index]
            verbose=True
        )

    @agent
    def training_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['treinamento_e_lancamento'], # type: ignore[index]
            verbose=True
        )

    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task'], # type: ignore[index]
        )

    @task
    def organize_task(self) -> Task:
        return Task(
            config=self.tasks_config['organizacao_de_topicos'], # type: ignore[index]
        )

    @task
    def content_creation_task(self) -> Task:
        return Task(
            config=self.tasks_config['criacao_de_apostilas'], # type: ignore[index]
        )

    @task
    def feedback_task(self) -> Task:
        return Task(
            config=self.tasks_config['feedback_e_avaliacao'], # type: ignore[index]
        )

    @task
    def interactivity_task(self) -> Task:
        return Task(
            config=self.tasks_config['integracao_de_recursos_interativos'], # type: ignore[index]
        )

    @task
    def version_management_task(self) -> Task:
        return Task(
            config=self.tasks_config['gerenciamento_de_variantes_e_atualizacoes'], # type: ignore[index]
        )

    @task
    def planning_task(self) -> Task:
        return Task(
            config=self.tasks_config['planejamento_inicial'], # type: ignore[index]
        )

    @task
    def development_task(self) -> Task:
        return Task(
            config=self.tasks_config['desenvolvimento_da_arquitetura_do_sistema'], # type: ignore[index]
        )

    @task
    def implementation_task(self) -> Task:
        return Task(
            config=self.tasks_config['implementacao_dos_agentes'], # type: ignore[index]
        )

    @task
    def editing_interface_task(self) -> Task:
        return Task(
            config=self.tasks_config['interface_de_revisao_e_edicao'], # type: ignore[index]
        )

    @task
    def testing_task(self) -> Task:
        return Task(
            config=self.tasks_config['testes_e_validacao'], # type: ignore[index]
        )

    @task
    def training_task(self) -> Task:
        return Task(
            config=self.tasks_config['treinamento_e_lancamento'], # type: ignore[index]
        )

    @crew
    def crew(self) -> Crew:
        """Creates the CreateCrew crew"""
        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
        )

