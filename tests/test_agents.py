"""Tests for the agent system."""
import pytest
from src.agents import BaseAgent, AgentStatus, ResearchAgent, TaskAgent, CoordinatorAgent
from src.agents import AgentManager, get_agent_manager
from src.ai import Message


class MockAIProvider:
    """Mock AI provider for testing."""
    
    def __init__(self, api_key: str, model: str):
        self.api_key = api_key
        self.model = model
    
    async def generate(self, messages, **kwargs):
        from src.ai import AIResponse
        return AIResponse(
            content="Mock response",
            model=self.model,
            usage={"prompt_tokens": 10, "completion_tokens": 20, "total_tokens": 30}
        )
    
    def generate_sync(self, messages, **kwargs):
        from src.ai import AIResponse
        return AIResponse(
            content="Mock response",
            model=self.model,
            usage={"prompt_tokens": 10, "completion_tokens": 20, "total_tokens": 30}
        )


@pytest.fixture
def mock_provider():
    """Fixture for mock AI provider."""
    return MockAIProvider("test_key", "test_model")


@pytest.fixture
def research_agent(mock_provider):
    """Fixture for research agent."""
    return ResearchAgent("test_research", mock_provider)


@pytest.fixture
def agent_manager():
    """Fixture for agent manager."""
    return AgentManager(max_agents=5)


def test_agent_initialization(research_agent):
    """Test agent initialization."""
    assert research_agent.agent_id == "test_research"
    assert research_agent.name == "Research Agent"
    assert research_agent.state.status == AgentStatus.IDLE


def test_agent_status_update(research_agent):
    """Test agent status updates."""
    research_agent.update_status(AgentStatus.THINKING, "Test task")
    assert research_agent.state.status == AgentStatus.THINKING
    assert research_agent.state.current_task == "Test task"


def test_agent_memory(research_agent):
    """Test agent memory operations."""
    research_agent.add_to_memory("key1", "value1")
    assert research_agent.get_from_memory("key1") == "value1"
    assert research_agent.get_from_memory("nonexistent", "default") == "default"


def test_agent_message_history(research_agent):
    """Test message history."""
    research_agent.add_message("user", "Hello")
    research_agent.add_message("assistant", "Hi there")
    
    history = research_agent.get_conversation_history()
    assert len(history) >= 3  # system + 2 messages
    assert history[1].role == "user"
    assert history[2].role == "assistant"


@pytest.mark.asyncio
async def test_agent_process(research_agent):
    """Test agent processing."""
    response = await research_agent.process("Test input")
    assert response == "Mock response"
    assert research_agent.state.status == AgentStatus.IDLE


def test_agent_process_sync(research_agent):
    """Test synchronous agent processing."""
    response = research_agent.process_sync("Test input")
    assert response == "Mock response"
    assert research_agent.state.status == AgentStatus.IDLE


def test_agent_manager_registration(agent_manager, research_agent):
    """Test agent registration."""
    assert agent_manager.register_agent(research_agent) is True
    assert len(agent_manager.agents) == 1
    assert agent_manager.get_agent("test_research") == research_agent


def test_agent_manager_max_agents(agent_manager, mock_provider):
    """Test max agents limit."""
    for i in range(5):
        agent = ResearchAgent(f"agent_{i}", mock_provider)
        assert agent_manager.register_agent(agent) is True
    
    # Should fail on 6th agent
    extra_agent = ResearchAgent("agent_extra", mock_provider)
    assert agent_manager.register_agent(extra_agent) is False


def test_agent_manager_unregister(agent_manager, research_agent):
    """Test agent unregistration."""
    agent_manager.register_agent(research_agent)
    assert agent_manager.unregister_agent("test_research") is True
    assert len(agent_manager.agents) == 0
    assert research_agent.state.status == AgentStatus.STOPPED


def test_agent_manager_list_agents(agent_manager, mock_provider):
    """Test listing agents."""
    agent1 = ResearchAgent("agent_1", mock_provider)
    agent2 = TaskAgent("agent_2", mock_provider)
    
    agent_manager.register_agent(agent1)
    agent_manager.register_agent(agent2)
    
    agents = agent_manager.list_agents()
    assert len(agents) == 2
    assert agents[0]["agent_id"] == "agent_1"
    assert agents[1]["agent_id"] == "agent_2"


def test_agent_manager_get_by_status(agent_manager, mock_provider):
    """Test getting agents by status."""
    agent1 = ResearchAgent("agent_1", mock_provider)
    agent2 = TaskAgent("agent_2", mock_provider)
    
    agent_manager.register_agent(agent1)
    agent_manager.register_agent(agent2)
    
    agent1.update_status(AgentStatus.THINKING)
    
    idle_agents = agent_manager.get_agents_by_status(AgentStatus.IDLE)
    thinking_agents = agent_manager.get_agents_by_status(AgentStatus.THINKING)
    
    assert len(idle_agents) == 1
    assert len(thinking_agents) == 1
    assert thinking_agents[0] == agent1


def test_agent_state_summary(research_agent):
    """Test agent state summary."""
    research_agent.add_message("user", "Test")
    research_agent.add_to_memory("key", "value")
    
    summary = research_agent.get_state_summary()
    
    assert summary["agent_id"] == "test_research"
    assert summary["name"] == "Research Agent"
    assert summary["status"] == "idle"
    assert summary["message_count"] == 1
    assert "key" in summary["memory_keys"]
