"""Base agent class for the AI Agent System."""
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from enum import Enum
from dataclasses import dataclass, field
from datetime import datetime
from src.ai import AIProvider, Message
from src.core.logger import get_logger
from src.utils import format_timestamp

logger = get_logger(__name__)


class AgentStatus(Enum):
    """Agent status enumeration."""
    IDLE = "idle"
    THINKING = "thinking"
    WORKING = "working"
    WAITING = "waiting"
    ERROR = "error"
    STOPPED = "stopped"


@dataclass
class AgentState:
    """Represents the current state of an agent."""
    status: AgentStatus = AgentStatus.IDLE
    current_task: Optional[str] = None
    memory: Dict[str, Any] = field(default_factory=dict)
    message_history: List[Message] = field(default_factory=list)
    created_at: str = field(default_factory=format_timestamp)
    last_updated: str = field(default_factory=format_timestamp)


class BaseAgent(ABC):
    """Abstract base class for all agents in the system."""
    
    def __init__(
        self,
        agent_id: str,
        name: str,
        ai_provider: AIProvider,
        system_prompt: Optional[str] = None,
        **kwargs
    ):
        """Initialize the base agent.
        
        Args:
            agent_id: Unique identifier for this agent
            name: Human-readable name for the agent
            ai_provider: AI provider instance to use
            system_prompt: System prompt for the agent
            **kwargs: Additional agent-specific configuration
        """
        self.agent_id = agent_id
        self.name = name
        self.ai_provider = ai_provider
        self.system_prompt = system_prompt or self._default_system_prompt()
        self.config = kwargs
        self.state = AgentState()
        
        logger.info("Agent initialized", agent_id=agent_id, name=name)
    
    def _default_system_prompt(self) -> str:
        """Get the default system prompt for this agent type."""
        return f"You are {self.name}, an AI agent designed to help with various tasks."
    
    def update_status(self, status: AgentStatus, task: Optional[str] = None):
        """Update the agent's status.
        
        Args:
            status: New status
            task: Optional current task description
        """
        self.state.status = status
        self.state.current_task = task
        self.state.last_updated = format_timestamp()
        logger.debug("Agent status updated", agent_id=self.agent_id, status=status.value)
    
    def add_to_memory(self, key: str, value: Any):
        """Add or update a value in the agent's memory.
        
        Args:
            key: Memory key
            value: Value to store
        """
        self.state.memory[key] = value
        logger.debug("Memory updated", agent_id=self.agent_id, key=key)
    
    def get_from_memory(self, key: str, default: Any = None) -> Any:
        """Retrieve a value from the agent's memory.
        
        Args:
            key: Memory key
            default: Default value if key not found
            
        Returns:
            Stored value or default
        """
        return self.state.memory.get(key, default)
    
    def add_message(self, role: str, content: str):
        """Add a message to the conversation history.
        
        Args:
            role: Message role ('user', 'assistant', 'system')
            content: Message content
        """
        message = Message(role=role, content=content)
        self.state.message_history.append(message)
    
    def get_conversation_history(self) -> List[Message]:
        """Get the full conversation history including system prompt.
        
        Returns:
            List of messages
        """
        messages = [Message(role="system", content=self.system_prompt)]
        messages.extend(self.state.message_history)
        return messages
    
    @abstractmethod
    async def process(self, input_data: str) -> str:
        """Process input and generate a response.
        
        Args:
            input_data: Input to process
            
        Returns:
            Agent's response
        """
        pass
    
    @abstractmethod
    def process_sync(self, input_data: str) -> str:
        """Synchronous version of process.
        
        Args:
            input_data: Input to process
            
        Returns:
            Agent's response
        """
        pass
    
    def get_state_summary(self) -> Dict[str, Any]:
        """Get a summary of the agent's current state.
        
        Returns:
            Dictionary with state information
        """
        return {
            "agent_id": self.agent_id,
            "name": self.name,
            "status": self.state.status.value,
            "current_task": self.state.current_task,
            "message_count": len(self.state.message_history),
            "memory_keys": list(self.state.memory.keys()),
            "created_at": self.state.created_at,
            "last_updated": self.state.last_updated,
        }
