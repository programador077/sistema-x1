"""Specialized agent implementations."""
from typing import Optional
from src.agents.base_agent import BaseAgent, AgentStatus
from src.ai import AIProvider, Message
from src.ai.prompt_manager import get_prompt_manager
from src.core.logger import get_logger

logger = get_logger(__name__)
prompt_manager = get_prompt_manager()


class ResearchAgent(BaseAgent):
    """Agent specialized in research and information gathering."""
    
    def __init__(
        self,
        agent_id: str,
        ai_provider: AIProvider,
        name: str = "Research Agent",
        **kwargs
    ):
        """Initialize research agent."""
        system_prompt = prompt_manager.render(
            "research_agent",
            task="Gather and analyze information on requested topics"
        )
        super().__init__(agent_id, name, ai_provider, system_prompt, **kwargs)
    
    async def process(self, input_data: str) -> str:
        """Process research request asynchronously."""
        self.update_status(AgentStatus.THINKING, f"Researching: {input_data[:50]}...")
        
        self.add_message("user", input_data)
        messages = self.get_conversation_history()
        
        try:
            response = await self.ai_provider.generate(messages)
            self.add_message("assistant", response.content)
            self.update_status(AgentStatus.IDLE)
            
            logger.info("Research completed", agent_id=self.agent_id, tokens=response.usage["total_tokens"])
            return response.content
        except Exception as e:
            self.update_status(AgentStatus.ERROR, str(e))
            logger.error("Research failed", agent_id=self.agent_id, error=str(e))
            raise
    
    def process_sync(self, input_data: str) -> str:
        """Process research request synchronously."""
        self.update_status(AgentStatus.THINKING, f"Researching: {input_data[:50]}...")
        
        self.add_message("user", input_data)
        messages = self.get_conversation_history()
        
        try:
            response = self.ai_provider.generate_sync(messages)
            self.add_message("assistant", response.content)
            self.update_status(AgentStatus.IDLE)
            
            logger.info("Research completed", agent_id=self.agent_id, tokens=response.usage["total_tokens"])
            return response.content
        except Exception as e:
            self.update_status(AgentStatus.ERROR, str(e))
            logger.error("Research failed", agent_id=self.agent_id, error=str(e))
            raise


class TaskAgent(BaseAgent):
    """Agent specialized in executing specific tasks."""
    
    def __init__(
        self,
        agent_id: str,
        ai_provider: AIProvider,
        name: str = "Task Agent",
        **kwargs
    ):
        """Initialize task agent."""
        system_prompt = prompt_manager.render(
            "task_agent",
            task="Execute assigned tasks efficiently",
            context="General purpose task execution"
        )
        super().__init__(agent_id, name, ai_provider, system_prompt, **kwargs)
    
    async def process(self, input_data: str) -> str:
        """Process task asynchronously."""
        self.update_status(AgentStatus.WORKING, f"Executing: {input_data[:50]}...")
        
        self.add_message("user", input_data)
        messages = self.get_conversation_history()
        
        try:
            response = await self.ai_provider.generate(messages)
            self.add_message("assistant", response.content)
            self.update_status(AgentStatus.IDLE)
            
            logger.info("Task completed", agent_id=self.agent_id, tokens=response.usage["total_tokens"])
            return response.content
        except Exception as e:
            self.update_status(AgentStatus.ERROR, str(e))
            logger.error("Task failed", agent_id=self.agent_id, error=str(e))
            raise
    
    def process_sync(self, input_data: str) -> str:
        """Process task synchronously."""
        self.update_status(AgentStatus.WORKING, f"Executing: {input_data[:50]}...")
        
        self.add_message("user", input_data)
        messages = self.get_conversation_history()
        
        try:
            response = self.ai_provider.generate_sync(messages)
            self.add_message("assistant", response.content)
            self.update_status(AgentStatus.IDLE)
            
            logger.info("Task completed", agent_id=self.agent_id, tokens=response.usage["total_tokens"])
            return response.content
        except Exception as e:
            self.update_status(AgentStatus.ERROR, str(e))
            logger.error("Task failed", agent_id=self.agent_id, error=str(e))
            raise


class CoordinatorAgent(BaseAgent):
    """Agent specialized in coordinating multiple agents."""
    
    def __init__(
        self,
        agent_id: str,
        ai_provider: AIProvider,
        name: str = "Coordinator Agent",
        **kwargs
    ):
        """Initialize coordinator agent."""
        system_prompt = prompt_manager.render(
            "coordinator_agent",
            available_agents="Research Agent, Task Agent",
            objective="Coordinate multiple agents to accomplish complex goals"
        )
        super().__init__(agent_id, name, ai_provider, system_prompt, **kwargs)
    
    async def process(self, input_data: str) -> str:
        """Process coordination request asynchronously."""
        self.update_status(AgentStatus.THINKING, f"Coordinating: {input_data[:50]}...")
        
        self.add_message("user", input_data)
        messages = self.get_conversation_history()
        
        try:
            response = await self.ai_provider.generate(messages)
            self.add_message("assistant", response.content)
            self.update_status(AgentStatus.IDLE)
            
            logger.info("Coordination completed", agent_id=self.agent_id, tokens=response.usage["total_tokens"])
            return response.content
        except Exception as e:
            self.update_status(AgentStatus.ERROR, str(e))
            logger.error("Coordination failed", agent_id=self.agent_id, error=str(e))
            raise
    
    def process_sync(self, input_data: str) -> str:
        """Process coordination request synchronously."""
        self.update_status(AgentStatus.THINKING, f"Coordinating: {input_data[:50]}...")
        
        self.add_message("user", input_data)
        messages = self.get_conversation_history()
        
        try:
            response = self.ai_provider.generate_sync(messages)
            self.add_message("assistant", response.content)
            self.update_status(AgentStatus.IDLE)
            
            logger.info("Coordination completed", agent_id=self.agent_id, tokens=response.usage["total_tokens"])
            return response.content
        except Exception as e:
            self.update_status(AgentStatus.ERROR, str(e))
            logger.error("Coordination failed", agent_id=self.agent_id, error=str(e))
            raise
