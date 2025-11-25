"""Core configuration management for the AI Agent System."""
import os
from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # AI Provider Configuration
    openai_api_key: Optional[str] = Field(None, alias="OPENAI_API_KEY")
    anthropic_api_key: Optional[str] = Field(None, alias="ANTHROPIC_API_KEY")
    default_ai_provider: str = Field("openai", alias="DEFAULT_AI_PROVIDER")
    openai_model: str = Field("gpt-4-turbo-preview", alias="OPENAI_MODEL")
    anthropic_model: str = Field("claude-3-opus-20240229", alias="ANTHROPIC_MODEL")
    max_tokens: int = Field(4096, alias="MAX_TOKENS")
    temperature: float = Field(0.7, alias="TEMPERATURE")
    
    # System Configuration
    environment: str = Field("development", alias="ENVIRONMENT")
    log_level: str = Field("INFO", alias="LOG_LEVEL")
    log_format: str = Field("json", alias="LOG_FORMAT")
    
    # Agent Configuration
    max_agents: int = Field(10, alias="MAX_AGENTS")
    agent_timeout: int = Field(300, alias="AGENT_TIMEOUT")
    
    # Bot Configuration
    bot_name: str = Field("SistemaX1", alias="BOT_NAME")
    bot_prefix: str = Field("/", alias="BOT_PREFIX")
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# Global settings instance
_settings: Optional[Settings] = None


def get_settings() -> Settings:
    """Get the global settings instance."""
    global _settings
    if _settings is None:
        _settings = Settings()
    return _settings


def reload_settings() -> Settings:
    """Reload settings from environment."""
    global _settings
    _settings = Settings()
    return _settings
