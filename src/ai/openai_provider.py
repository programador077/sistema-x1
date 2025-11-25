"""OpenAI provider implementation."""
from typing import List, Optional
import openai
from src.ai.ai_provider import AIProvider, Message, AIResponse
from src.core.logger import get_logger

logger = get_logger(__name__)


class OpenAIProvider(AIProvider):
    """OpenAI API provider implementation."""
    
    def __init__(self, api_key: str, model: str = "gpt-4-turbo-preview", **kwargs):
        """Initialize OpenAI provider."""
        super().__init__(api_key, model, **kwargs)
        self.client = openai.OpenAI(api_key=api_key)
        self.async_client = openai.AsyncOpenAI(api_key=api_key)
        logger.info("OpenAI provider initialized", model=model)
    
    async def generate(
        self,
        messages: List[Message],
        max_tokens: Optional[int] = None,
        temperature: Optional[float] = None,
        **kwargs
    ) -> AIResponse:
        """Generate response using OpenAI API (async)."""
        formatted_messages = [
            {"role": msg.role, "content": msg.content}
            for msg in messages
        ]
        
        params = {
            "model": self.model,
            "messages": formatted_messages,
        }
        
        if max_tokens:
            params["max_tokens"] = max_tokens
        if temperature is not None:
            params["temperature"] = temperature
        
        params.update(kwargs)
        
        logger.debug("Generating response", model=self.model, message_count=len(messages))
        
        response = await self.async_client.chat.completions.create(**params)
        
        return AIResponse(
            content=response.choices[0].message.content,
            model=response.model,
            usage={
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens,
            },
            metadata={"finish_reason": response.choices[0].finish_reason}
        )
    
    def generate_sync(
        self,
        messages: List[Message],
        max_tokens: Optional[int] = None,
        temperature: Optional[float] = None,
        **kwargs
    ) -> AIResponse:
        """Generate response using OpenAI API (sync)."""
        formatted_messages = [
            {"role": msg.role, "content": msg.content}
            for msg in messages
        ]
        
        params = {
            "model": self.model,
            "messages": formatted_messages,
        }
        
        if max_tokens:
            params["max_tokens"] = max_tokens
        if temperature is not None:
            params["temperature"] = temperature
        
        params.update(kwargs)
        
        logger.debug("Generating response (sync)", model=self.model, message_count=len(messages))
        
        response = self.client.chat.completions.create(**params)
        
        return AIResponse(
            content=response.choices[0].message.content,
            model=response.model,
            usage={
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens,
            },
            metadata={"finish_reason": response.choices[0].finish_reason}
        )
