"""Anthropic (Claude) provider implementation."""
from typing import List, Optional
import anthropic
from src.ai.ai_provider import AIProvider, Message, AIResponse
from src.core.logger import get_logger

logger = get_logger(__name__)


class AnthropicProvider(AIProvider):
    """Anthropic Claude API provider implementation."""
    
    def __init__(self, api_key: str, model: str = "claude-3-opus-20240229", **kwargs):
        """Initialize Anthropic provider."""
        super().__init__(api_key, model, **kwargs)
        self.client = anthropic.Anthropic(api_key=api_key)
        self.async_client = anthropic.AsyncAnthropic(api_key=api_key)
        logger.info("Anthropic provider initialized", model=model)
    
    async def generate(
        self,
        messages: List[Message],
        max_tokens: Optional[int] = None,
        temperature: Optional[float] = None,
        **kwargs
    ) -> AIResponse:
        """Generate response using Anthropic API (async)."""
        # Separate system message from conversation
        system_message = None
        conversation_messages = []
        
        for msg in messages:
            if msg.role == "system":
                system_message = msg.content
            else:
                conversation_messages.append({
                    "role": msg.role,
                    "content": msg.content
                })
        
        params = {
            "model": self.model,
            "messages": conversation_messages,
            "max_tokens": max_tokens or 4096,
        }
        
        if system_message:
            params["system"] = system_message
        if temperature is not None:
            params["temperature"] = temperature
        
        params.update(kwargs)
        
        logger.debug("Generating response", model=self.model, message_count=len(messages))
        
        response = await self.async_client.messages.create(**params)
        
        return AIResponse(
            content=response.content[0].text,
            model=response.model,
            usage={
                "prompt_tokens": response.usage.input_tokens,
                "completion_tokens": response.usage.output_tokens,
                "total_tokens": response.usage.input_tokens + response.usage.output_tokens,
            },
            metadata={"stop_reason": response.stop_reason}
        )
    
    def generate_sync(
        self,
        messages: List[Message],
        max_tokens: Optional[int] = None,
        temperature: Optional[float] = None,
        **kwargs
    ) -> AIResponse:
        """Generate response using Anthropic API (sync)."""
        # Separate system message from conversation
        system_message = None
        conversation_messages = []
        
        for msg in messages:
            if msg.role == "system":
                system_message = msg.content
            else:
                conversation_messages.append({
                    "role": msg.role,
                    "content": msg.content
                })
        
        params = {
            "model": self.model,
            "messages": conversation_messages,
            "max_tokens": max_tokens or 4096,
        }
        
        if system_message:
            params["system"] = system_message
        if temperature is not None:
            params["temperature"] = temperature
        
        params.update(kwargs)
        
        logger.debug("Generating response (sync)", model=self.model, message_count=len(messages))
        
        response = self.client.messages.create(**params)
        
        return AIResponse(
            content=response.content[0].text,
            model=response.model,
            usage={
                "prompt_tokens": response.usage.input_tokens,
                "completion_tokens": response.usage.output_tokens,
                "total_tokens": response.usage.input_tokens + response.usage.output_tokens,
            },
            metadata={"stop_reason": response.stop_reason}
        )
