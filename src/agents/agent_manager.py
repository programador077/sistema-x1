"""Agent manager for orchestrating multiple agents."""
from typing import Dict, List, Optional, Type
from src.agents.base_agent import BaseAgent, AgentStatus
from src.core.logger import get_logger

logger = get_logger(__name__)


class AgentManager:
    """Manages and orchestrates multiple agents."""
    
    def __init__(self, max_agents: int = 10):
        """Initialize the agent manager.
        
        Args:
            max_agents: Maximum number of concurrent agents
        """
        self.agents: Dict[str, BaseAgent] = {}
        self.max_agents = max_agents
        logger.info("Agent manager initialized", max_agents=max_agents)
    
    def register_agent(self, agent: BaseAgent) -> bool:
        """Register a new agent.
        
        Args:
            agent: Agent instance to register
            
        Returns:
            True if registered successfully, False otherwise
        """
        if len(self.agents) >= self.max_agents:
            logger.warning("Max agents reached", current=len(self.agents), max=self.max_agents)
            return False
        
        if agent.agent_id in self.agents:
            logger.warning("Agent already registered", agent_id=agent.agent_id)
            return False
        
        self.agents[agent.agent_id] = agent
        logger.info("Agent registered", agent_id=agent.agent_id, name=agent.name)
        return True
    
    def unregister_agent(self, agent_id: str) -> bool:
        """Unregister an agent.
        
        Args:
            agent_id: ID of the agent to unregister
            
        Returns:
            True if unregistered successfully, False otherwise
        """
        if agent_id not in self.agents:
            logger.warning("Agent not found", agent_id=agent_id)
            return False
        
        agent = self.agents.pop(agent_id)
        agent.update_status(AgentStatus.STOPPED)
        logger.info("Agent unregistered", agent_id=agent_id)
        return True
    
    def get_agent(self, agent_id: str) -> Optional[BaseAgent]:
        """Get an agent by ID.
        
        Args:
            agent_id: Agent identifier
            
        Returns:
            Agent instance or None if not found
        """
        return self.agents.get(agent_id)
    
    def list_agents(self) -> List[Dict]:
        """List all registered agents with their states.
        
        Returns:
            List of agent state summaries
        """
        return [agent.get_state_summary() for agent in self.agents.values()]
    
    def get_agents_by_status(self, status: AgentStatus) -> List[BaseAgent]:
        """Get all agents with a specific status.
        
        Args:
            status: Status to filter by
            
        Returns:
            List of agents with the specified status
        """
        return [
            agent for agent in self.agents.values()
            if agent.state.status == status
        ]
    
    async def broadcast_message(self, message: str) -> Dict[str, str]:
        """Send a message to all agents and collect responses.
        
        Args:
            message: Message to broadcast
            
        Returns:
            Dictionary mapping agent IDs to their responses
        """
        responses = {}
        for agent_id, agent in self.agents.items():
            try:
                response = await agent.process(message)
                responses[agent_id] = response
            except Exception as e:
                logger.error("Agent failed to process message", agent_id=agent_id, error=str(e))
                responses[agent_id] = f"Error: {str(e)}"
        
        return responses
    
    def get_system_status(self) -> Dict:
        """Get overall system status.
        
        Returns:
            Dictionary with system status information
        """
        status_counts = {}
        for status in AgentStatus:
            status_counts[status.value] = len(self.get_agents_by_status(status))
        
        return {
            "total_agents": len(self.agents),
            "max_agents": self.max_agents,
            "status_breakdown": status_counts,
            "agents": self.list_agents(),
        }


# Global agent manager instance
_agent_manager: Optional[AgentManager] = None


def get_agent_manager(max_agents: int = 10) -> AgentManager:
    """Get the global agent manager instance.
    
    Args:
        max_agents: Maximum number of agents (only used on first call)
        
    Returns:
        AgentManager instance
    """
    global _agent_manager
    if _agent_manager is None:
        _agent_manager = AgentManager(max_agents)
    return _agent_manager
