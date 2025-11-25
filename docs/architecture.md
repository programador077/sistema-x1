# Arquitectura del Sistema

## Visión General

SistemaX1 es un sistema de IA modular basado en una arquitectura multi-agente. El sistema permite crear, gestionar y coordinar múltiples agentes especializados que pueden trabajar de forma independiente o colaborativa.

## Componentes Principales

### 1. AI Layer (Capa de IA)

Proporciona abstracción para diferentes proveedores de IA:

- **AIProvider**: Interfaz abstracta para proveedores
- **OpenAIProvider**: Implementación para OpenAI GPT
- **AnthropicProvider**: Implementación para Claude
- **PromptManager**: Gestión de templates de prompts

### 2. Agent System (Sistema de Agentes)

Núcleo del sistema multi-agente:

- **BaseAgent**: Clase base abstracta para todos los agentes
- **AgentState**: Estado y memoria de cada agente
- **AgentManager**: Orquestador de múltiples agentes
- **Specialized Agents**: ResearchAgent, TaskAgent, CoordinatorAgent

### 3. Bot Interface (Interfaz del Bot)

Capa de interacción con usuarios:

- **BotInterface**: Interfaz abstracta para bots
- **CLIBot**: Implementación de bot CLI interactivo

### 4. Core (Núcleo)

Funcionalidad fundamental del sistema:

- **Config**: Gestión de configuración y variables de entorno
- **Logger**: Sistema de logging estructurado

## Flujo de Datos

```
Usuario → Bot → AgentManager → Agent → AIProvider → API de IA
                                  ↓
                              AgentState (memoria)
```

## Patrones de Diseño

### 1. Strategy Pattern
Los diferentes proveedores de IA implementan la misma interfaz, permitiendo intercambiarlos fácilmente.

### 2. Template Method Pattern
BaseAgent define el esqueleto de operaciones, las subclases implementan detalles específicos.

### 3. Singleton Pattern
AgentManager y PromptManager usan instancias globales únicas.

### 4. Factory Pattern
El bot CLI crea diferentes tipos de agentes según la solicitud del usuario.

## Extensibilidad

### Agregar un Nuevo Proveedor de IA

```python
from src.ai import AIProvider, AIResponse

class MyProvider(AIProvider):
    async def generate(self, messages, **kwargs):
        # Implementación
        pass
```

### Agregar un Nuevo Tipo de Agente

```python
from src.agents import BaseAgent

class MyAgent(BaseAgent):
    async def process(self, input_data: str) -> str:
        # Lógica del agente
        pass
```

### Agregar un Nuevo Bot

```python
from src.bot import BotInterface

class MyBot(BotInterface):
    async def start(self):
        # Inicialización
        pass
```
