"""Prompt management and templating system."""
from typing import Dict, Any, Optional
from string import Template
from src.core.logger import get_logger

logger = get_logger(__name__)


class PromptTemplate:
    """Template for AI prompts with variable substitution."""
    
    def __init__(self, template: str, name: str = "unnamed"):
        """Initialize prompt template.
        
        Args:
            template: Template string with $variable placeholders
            name: Name identifier for this template
        """
        self.template = Template(template)
        self.name = name
        self.raw_template = template
    
    def render(self, **kwargs) -> str:
        """Render the template with provided variables.
        
        Args:
            **kwargs: Variables to substitute in the template
            
        Returns:
            Rendered prompt string
        """
        try:
            return self.template.safe_substitute(**kwargs)
        except Exception as e:
            logger.error("Failed to render template", template=self.name, error=str(e))
            return self.raw_template


class PromptManager:
    """Manages prompt templates for the AI system."""
    
    def __init__(self):
        """Initialize the prompt manager."""
        self.templates: Dict[str, PromptTemplate] = {}
        self._load_default_templates()
    
    def _load_default_templates(self):
        """Load default system prompts."""
        # System prompts for different agent types
        self.register_template(
            "agent_system",
            """You are an AI agent named $agent_name.
Your role: $role
Your capabilities: $capabilities

Always be helpful, accurate, and professional in your responses."""
        )
        
        self.register_template(
            "research_agent",
            """You are a research agent specialized in gathering and analyzing information.
Your task is to: $task
Focus on providing accurate, well-sourced information.
Be thorough but concise."""
        )
        
        self.register_template(
            "task_agent",
            """You are a task execution agent.
Task: $task
Context: $context
Execute the task efficiently and report results clearly."""
        )
        
        self.register_template(
            "coordinator_agent",
            """You are a coordinator agent managing multiple sub-agents.
Available agents: $available_agents
Current objective: $objective
Delegate tasks appropriately and synthesize results."""
        )
    
    def register_template(self, name: str, template: str) -> None:
        """Register a new prompt template.
        
        Args:
            name: Unique identifier for the template
            template: Template string with $variable placeholders
        """
        self.templates[name] = PromptTemplate(template, name)
        logger.debug("Registered prompt template", name=name)
    
    def get_template(self, name: str) -> Optional[PromptTemplate]:
        """Get a template by name.
        
        Args:
            name: Template identifier
            
        Returns:
            PromptTemplate if found, None otherwise
        """
        return self.templates.get(name)
    
    def render(self, name: str, **kwargs) -> str:
        """Render a template by name with variables.
        
        Args:
            name: Template identifier
            **kwargs: Variables to substitute
            
        Returns:
            Rendered prompt string or empty string if template not found
        """
        template = self.get_template(name)
        if template:
            return template.render(**kwargs)
        logger.warning("Template not found", name=name)
        return ""


# Global prompt manager instance
_prompt_manager: Optional[PromptManager] = None


def get_prompt_manager() -> PromptManager:
    """Get the global prompt manager instance."""
    global _prompt_manager
    if _prompt_manager is None:
        _prompt_manager = PromptManager()
    return _prompt_manager
