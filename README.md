# SistemaX1 - AI Agent System

Sistema modular de inteligencia artificial con arquitectura multi-agente, bot conversacional y capacidades de procesamiento de lenguaje natural.

## 🚀 Características

- **Arquitectura Multi-Agente**: Sistema escalable con múltiples agentes especializados
- **Agentes Especializados**: Research, Task, y Coordinator agents
- **Múltiples Proveedores de IA**: Soporte para OpenAI y Anthropic Claude
- **Bot CLI Interactivo**: Interfaz de línea de comandos con Rich UI
- **Sistema de Prompts**: Gestión de templates de prompts
- **Logging Estructurado**: Logs en JSON para análisis
- **Configuración Flexible**: Variables de entorno con validación

## 📋 Requisitos

- Python 3.9 o superior
- API key de OpenAI o Anthropic (opcional para desarrollo)

## 🔧 Instalación

### 1. Clonar el repositorio

```bash
cd /Users/programadorx/Desktop/Sistemax1
```

### 2. Crear entorno virtual

```bash
python3 -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

```bash
cp .env.example .env
```

Edita `.env` y agrega tus API keys:

```env
OPENAI_API_KEY=tu_api_key_aqui
# o
ANTHROPIC_API_KEY=tu_api_key_aqui
```

## 🎮 Uso

### Ejecutar el Bot CLI

```bash
python -m src.bot.cli_bot
```

### Comandos Disponibles

Una vez dentro del bot:

- `/crear <tipo>` - Crear un nuevo agente (research, task, coordinator)
- `/listar` - Listar todos los agentes
- `/seleccionar <id>` - Seleccionar un agente para interactuar
- `/estado` - Ver estado del sistema
- `/eliminar <id>` - Eliminar un agente
- `/ayuda` - Mostrar ayuda
- `/salir` - Salir del bot

### Ejemplo de Uso

```
/ crear research
✓ Agente 'Research Agent' creado con ID: research_1

/ ¿Cuáles son las últimas tendencias en IA?
[El agente responde con información detallada]

/ crear task
✓ Agente 'Task Agent' creado con ID: task_1

/ listar
[Muestra tabla con todos los agentes]
```

## 🏗️ Arquitectura

```
sistemax1/
├── src/
│   ├── agents/          # Sistema de agentes
│   │   ├── base_agent.py
│   │   ├── specialized_agents.py
│   │   └── agent_manager.py
│   ├── bot/             # Interfaz del bot
│   │   ├── bot_interface.py
│   │   └── cli_bot.py
│   ├── ai/              # Integración con IA
│   │   ├── ai_provider.py
│   │   ├── openai_provider.py
│   │   ├── anthropic_provider.py
│   │   └── prompt_manager.py
│   ├── core/            # Funcionalidad core
│   │   ├── config.py
│   │   └── logger.py
│   └── utils/           # Utilidades
│       └── helpers.py
├── config/              # Configuración
├── tests/               # Tests
├── docs/                # Documentación
└── .env                 # Variables de entorno
```

## 🤖 Tipos de Agentes

### Research Agent
Especializado en investigación y análisis de información. Ideal para:
- Búsqueda de información
- Análisis de datos
- Resúmenes y síntesis

### Task Agent
Especializado en ejecución de tareas específicas. Ideal para:
- Tareas puntuales
- Procesamiento de datos
- Ejecución de comandos

### Coordinator Agent
Especializado en coordinar múltiples agentes. Ideal para:
- Tareas complejas multi-paso
- Delegación de trabajo
- Síntesis de resultados

## 🔌 Proveedores de IA

### OpenAI
```python
from src.ai import OpenAIProvider

provider = OpenAIProvider(api_key="...", model="gpt-4-turbo-preview")
```

### Anthropic Claude
```python
from src.ai import AnthropicProvider

provider = AnthropicProvider(api_key="...", model="claude-3-opus-20240229")
```

## 🧪 Testing

```bash
# Ejecutar todos los tests
pytest tests/ -v

# Con cobertura
pytest tests/ --cov=src --cov-report=html

# Tests específicos
pytest tests/test_agents.py -v
```

## 🛠️ Desarrollo

### Code Quality

```bash
# Formatear código
black src/

# Linting
flake8 src/

# Type checking
mypy src/
```

### Agregar un Nuevo Agente

```python
from src.agents import BaseAgent, AgentStatus

class MyCustomAgent(BaseAgent):
    async def process(self, input_data: str) -> str:
        # Tu lógica aquí
        pass
    
    def process_sync(self, input_data: str) -> str:
        # Versión síncrona
        pass
```

## 📚 Documentación Adicional

- [Arquitectura del Sistema](docs/architecture.md)
- [Ejemplos de Uso](docs/examples.md)

## 🤝 Contribución

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📝 Licencia

Este proyecto está bajo la Licencia MIT.

## 👤 Autor

**ProgramadorX**

## 🙏 Agradecimientos

- OpenAI por su API
- Anthropic por Claude
- La comunidad de Python
