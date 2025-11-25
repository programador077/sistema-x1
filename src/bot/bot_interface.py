"""Abstract bot interface for the AI Agent System."""
from abc import ABC, abstractmethod
from typing import Optional, Dict, Any
from src.agents import AgentManager
from src.core.logger import get_logger

logger = get_logger(__name__)


class BotInterface(ABC):
    """Abstract base class for bot implementations."""
    
    def __init__(self, agent_manager: AgentManager, bot_name: str = "Bot"):
        """Initialize the bot interface.
        
        Args:
            agent_manager: Agent manager instance
            bot_name: Name of the bot
        """
        self.agent_manager = agent_manager
        self.bot_name = bot_name
        self.is_running = False
        logger.info("Bot interface initialized", bot_name=bot_name)
    
    @abstractmethod
    async def start(self):
        """Start the bot."""
        pass
    
    @abstractmethod
    async def stop(self):
        """Stop the bot."""
        pass
    
    @abstractmethod
    async def handle_message(self, message: str, context: Optional[Dict[str, Any]] = None) -> str:
        """Handle an incoming message.
        
        Args:
            message: The message to handle
            context: Optional context information
            
        Returns:
            Bot's response
        """
        pass
    
    def get_status(self) -> Dict[str, Any]:
        """Get the bot's current status.
        
        Returns:
            Dictionary with status information
        """
        return {
            "bot_name": self.bot_name,
            "is_running": self.is_running,
            "agent_manager_status": self.agent_manager.get_system_status(),
        }
