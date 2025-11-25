"""Tests for the bot interface."""
import pytest
from src.bot import BotInterface, CLIBot
from src.agents import AgentManager


class MockBot(BotInterface):
    """Mock bot for testing."""
    
    async def start(self):
        self.is_running = True
    
    async def stop(self):
        self.is_running = False
    
    async def handle_message(self, message: str, context=None) -> str:
        return f"Echo: {message}"


@pytest.fixture
def agent_manager():
    """Fixture for agent manager."""
    return AgentManager(max_agents=5)


@pytest.fixture
def mock_bot(agent_manager):
    """Fixture for mock bot."""
    return MockBot(agent_manager, "TestBot")


def test_bot_initialization(mock_bot):
    """Test bot initialization."""
    assert mock_bot.bot_name == "TestBot"
    assert mock_bot.is_running is False


@pytest.mark.asyncio
async def test_bot_start_stop(mock_bot):
    """Test bot start and stop."""
    await mock_bot.start()
    assert mock_bot.is_running is True
    
    await mock_bot.stop()
    assert mock_bot.is_running is False


@pytest.mark.asyncio
async def test_bot_handle_message(mock_bot):
    """Test message handling."""
    response = await mock_bot.handle_message("Hello")
    assert response == "Echo: Hello"


def test_bot_get_status(mock_bot):
    """Test getting bot status."""
    status = mock_bot.get_status()
    
    assert status["bot_name"] == "TestBot"
    assert status["is_running"] is False
    assert "agent_manager_status" in status
