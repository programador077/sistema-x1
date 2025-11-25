# Ejemplos de Uso

## Ejemplo 1: Uso Básico del Bot CLI

```bash
# Iniciar el bot
python -m src.bot.cli_bot

# Crear un agente de investigación
/ crear research

# Hacer una pregunta
/ ¿Qué es el aprendizaje por refuerzo?

# Ver todos los agentes
/ listar

# Salir
/ salir
```

## Ejemplo 2: Uso Programático

### Crear y Usar un Agente

```python
import asyncio
from src.ai import OpenAIProvider
from src.agents import ResearchAgent
from src.core import setup_logging, get_settings

async def main():
    # Configurar logging
    setup_logging()
    settings = get_settings()
    
    # Crear proveedor de IA
    provider = OpenAIProvider(
        api_key=settings.openai_api_key,
        model=settings.openai_model
    )
    
    # Crear agente
    agent = ResearchAgent("research_1", provider)
    
    # Procesar consulta
    response = await agent.process("Explica la computación cuántica")
    print(response)
    
    # Ver estado del agente
    print(agent.get_state_summary())

asyncio.run(main())
```

## Ejemplo 3: Gestión de Múltiples Agentes

```python
import asyncio
from src.ai import OpenAIProvider
from src.agents import ResearchAgent, TaskAgent, get_agent_manager
from src.core import get_settings

async def main():
    settings = get_settings()
    provider = OpenAIProvider(
        settings.openai_api_key,
        settings.openai_model
    )
    
    # Obtener gestor de agentes
    manager = get_agent_manager(max_agents=5)
    
    # Crear múltiples agentes
    research = ResearchAgent("research_1", provider)
    task = TaskAgent("task_1", provider)
    
    # Registrar agentes
    manager.register_agent(research)
    manager.register_agent(task)
    
    # Enviar mensaje a todos los agentes
    responses = await manager.broadcast_message("Hola, ¿cómo estás?")
    
    for agent_id, response in responses.items():
        print(f"{agent_id}: {response}")
    
    # Ver estado del sistema
    status = manager.get_system_status()
    print(f"Total de agentes: {status['total_agents']}")

asyncio.run(main())
```

## Ejemplo 4: Agente Personalizado

```python
from src.agents import BaseAgent, AgentStatus
from src.ai import AIProvider

class TranslatorAgent(BaseAgent):
    """Agente especializado en traducción."""
    
    def __init__(self, agent_id: str, ai_provider: AIProvider):
        system_prompt = """Eres un agente traductor experto.
        Traduce textos con precisión manteniendo el contexto y tono."""
        super().__init__(agent_id, "Translator Agent", ai_provider, system_prompt)
    
    async def process(self, input_data: str) -> str:
        self.update_status(AgentStatus.WORKING, "Traduciendo...")
        
        # Agregar instrucción de traducción
        prompt = f"Traduce el siguiente texto al español:\n\n{input_data}"
        self.add_message("user", prompt)
        
        messages = self.get_conversation_history()
        response = await self.ai_provider.generate(messages)
        
        self.add_message("assistant", response.content)
        self.update_status(AgentStatus.IDLE)
        
        return response.content
    
    def process_sync(self, input_data: str) -> str:
        # Implementación síncrona similar
        pass

# Uso
translator = TranslatorAgent("translator_1", provider)
result = await translator.process("Hello, how are you?")
```

## Ejemplo 5: Gestión de Prompts

```python
from src.ai import get_prompt_manager

# Obtener gestor de prompts
pm = get_prompt_manager()

# Registrar nuevo template
pm.register_template(
    "code_reviewer",
    """Eres un revisor de código experto.
    Lenguaje: $language
    Enfoque: $focus
    
    Revisa el código con atención a: $criteria"""
)

# Usar el template
prompt = pm.render(
    "code_reviewer",
    language="Python",
    focus="Seguridad y rendimiento",
    criteria="vulnerabilidades, optimizaciones, mejores prácticas"
)

print(prompt)
```

## Ejemplo 6: Uso con Anthropic Claude

```python
from src.ai import AnthropicProvider
from src.agents import ResearchAgent
from src.core import get_settings

settings = get_settings()

# Crear proveedor de Anthropic
provider = AnthropicProvider(
    api_key=settings.anthropic_api_key,
    model=settings.anthropic_model
)

# Crear agente con Claude
agent = ResearchAgent("claude_research", provider)

# Usar normalmente
response = await agent.process("Analiza las tendencias en IA 2024")
```

## Ejemplo 7: Memoria del Agente

```python
# Guardar información en memoria
agent.add_to_memory("user_preference", "respuestas concisas")
agent.add_to_memory("context", {"topic": "IA", "level": "avanzado"})

# Recuperar de memoria
preference = agent.get_from_memory("user_preference")
context = agent.get_from_memory("context", {})

# Usar en procesamiento
if preference == "respuestas concisas":
    # Ajustar comportamiento
    pass
```
