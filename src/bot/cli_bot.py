"""Command-line interface bot implementation."""
import asyncio
from typing import Optional, Dict, Any
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table
from rich.markdown import Markdown
from src.bot.bot_interface import BotInterface
from src.agents import AgentManager, get_agent_manager, ResearchAgent, TaskAgent, CoordinatorAgent
from src.ai import OpenAIProvider, AnthropicProvider
from src.core import get_settings, setup_logging, get_logger

console = Console()
logger = get_logger(__name__)


class CLIBot(BotInterface):
    """Command-line interface bot."""
    
    def __init__(self, agent_manager: Optional[AgentManager] = None):
        """Initialize CLI bot."""
        if agent_manager is None:
            agent_manager = get_agent_manager()
        
        settings = get_settings()
        super().__init__(agent_manager, settings.bot_name)
        self.settings = settings
        self.current_agent_id: Optional[str] = None
    
    async def start(self):
        """Start the CLI bot."""
        self.is_running = True
        setup_logging()
        
        console.print(Panel.fit(
            f"[bold cyan]{self.bot_name}[/bold cyan]\n"
            "Sistema de IA con Agentes Inteligentes\n\n"
            "Escribe 'ayuda' para ver comandos disponibles",
            border_style="cyan"
        ))
        
        await self._main_loop()
    
    async def stop(self):
        """Stop the CLI bot."""
        self.is_running = False
        console.print("\n[yellow]Bot detenido. ¡Hasta luego![/yellow]")
    
    async def _main_loop(self):
        """Main interaction loop."""
        while self.is_running:
            try:
                user_input = await asyncio.to_thread(
                    Prompt.ask,
                    f"\n[bold green]{self.settings.bot_prefix}[/bold green]"
                )
                
                if not user_input.strip():
                    continue
                
                response = await self.handle_message(user_input)
                
                if response:
                    console.print(Panel(
                        Markdown(response),
                        title="[bold blue]Respuesta[/bold blue]",
                        border_style="blue"
                    ))
                
            except KeyboardInterrupt:
                await self.stop()
                break
            except Exception as e:
                console.print(f"[red]Error: {str(e)}[/red]")
                logger.error("Error in main loop", error=str(e))
    
    async def handle_message(self, message: str, context: Optional[Dict[str, Any]] = None) -> str:
        """Handle user message and route to appropriate handler."""
        message = message.strip()
        
        # Check for commands
        if message.startswith(self.settings.bot_prefix):
            return await self._handle_command(message[len(self.settings.bot_prefix):])
        
        # Route to current agent if one is selected
        if self.current_agent_id:
            agent = self.agent_manager.get_agent(self.current_agent_id)
            if agent:
                try:
                    response = await agent.process(message)
                    return response
                except Exception as e:
                    return f"Error procesando mensaje: {str(e)}"
            else:
                self.current_agent_id = None
                return "El agente seleccionado ya no está disponible."
        
        return "No hay agente seleccionado. Usa '/crear <tipo>' para crear uno o '/ayuda' para ver comandos."
    
    async def _handle_command(self, command: str) -> str:
        """Handle bot commands."""
        parts = command.split(maxsplit=1)
        cmd = parts[0].lower()
        args = parts[1] if len(parts) > 1 else ""
        
        if cmd == "ayuda" or cmd == "help":
            return self._get_help_text()
        
        elif cmd == "crear" or cmd == "create":
            return await self._create_agent(args)
        
        elif cmd == "listar" or cmd == "list":
            return self._list_agents()
        
        elif cmd == "seleccionar" or cmd == "select":
            return self._select_agent(args)
        
        elif cmd == "estado" or cmd == "status":
            return self._get_status()
        
        elif cmd == "eliminar" or cmd == "delete":
            return self._delete_agent(args)
        
        elif cmd == "salir" or cmd == "exit" or cmd == "quit":
            await self.stop()
            return ""
        
        else:
            return f"Comando desconocido: '{cmd}'. Usa '/ayuda' para ver comandos disponibles."
    
    def _get_help_text(self) -> str:
        """Get help text with available commands."""
        return """
## Comandos Disponibles

- `/crear <tipo>` - Crear un nuevo agente (research, task, coordinator)
- `/listar` - Listar todos los agentes
- `/seleccionar <id>` - Seleccionar un agente para interactuar
- `/estado` - Ver estado del sistema
- `/eliminar <id>` - Eliminar un agente
- `/ayuda` - Mostrar esta ayuda
- `/salir` - Salir del bot

## Tipos de Agentes

- **research** - Agente de investigación y análisis
- **task** - Agente de ejecución de tareas
- **coordinator** - Agente coordinador de múltiples agentes
"""
    
    async def _create_agent(self, agent_type: str) -> str:
        """Create a new agent."""
        agent_type = agent_type.lower().strip()
        
        if not agent_type:
            return "Especifica el tipo de agente: research, task, o coordinator"
        
        # Get AI provider
        try:
            if self.settings.default_ai_provider == "openai":
                if not self.settings.openai_api_key:
                    return "Error: OPENAI_API_KEY no configurada en .env"
                provider = OpenAIProvider(
                    self.settings.openai_api_key,
                    self.settings.openai_model
                )
            elif self.settings.default_ai_provider == "anthropic":
                if not self.settings.anthropic_api_key:
                    return "Error: ANTHROPIC_API_KEY no configurada en .env"
                provider = AnthropicProvider(
                    self.settings.anthropic_api_key,
                    self.settings.anthropic_model
                )
            else:
                return f"Proveedor de IA no soportado: {self.settings.default_ai_provider}"
        except Exception as e:
            return f"Error inicializando proveedor de IA: {str(e)}"
        
        # Create agent
        agent_id = f"{agent_type}_{len(self.agent_manager.agents) + 1}"
        
        try:
            if agent_type == "research":
                agent = ResearchAgent(agent_id, provider)
            elif agent_type == "task":
                agent = TaskAgent(agent_id, provider)
            elif agent_type == "coordinator":
                agent = CoordinatorAgent(agent_id, provider)
            else:
                return f"Tipo de agente desconocido: {agent_type}"
            
            if self.agent_manager.register_agent(agent):
                self.current_agent_id = agent_id
                return f"✓ Agente '{agent.name}' creado con ID: {agent_id}\n(Ahora seleccionado para interacción)"
            else:
                return "Error: No se pudo registrar el agente (límite alcanzado?)"
        
        except Exception as e:
            return f"Error creando agente: {str(e)}"
    
    def _list_agents(self) -> str:
        """List all agents."""
        agents = self.agent_manager.list_agents()
        
        if not agents:
            return "No hay agentes registrados. Usa '/crear <tipo>' para crear uno."
        
        table = Table(title="Agentes Registrados")
        table.add_column("ID", style="cyan")
        table.add_column("Nombre", style="green")
        table.add_column("Estado", style="yellow")
        table.add_column("Mensajes", style="blue")
        
        for agent in agents:
            selected = "→ " if agent["agent_id"] == self.current_agent_id else ""
            table.add_row(
                selected + agent["agent_id"],
                agent["name"],
                agent["status"],
                str(agent["message_count"])
            )
        
        console.print(table)
        return ""
    
    def _select_agent(self, agent_id: str) -> str:
        """Select an agent for interaction."""
        agent_id = agent_id.strip()
        
        if not agent_id:
            return "Especifica el ID del agente"
        
        agent = self.agent_manager.get_agent(agent_id)
        if agent:
            self.current_agent_id = agent_id
            return f"✓ Agente '{agent.name}' seleccionado"
        else:
            return f"Agente no encontrado: {agent_id}"
    
    def _get_status(self) -> str:
        """Get system status."""
        status = self.agent_manager.get_system_status()
        
        return f"""
## Estado del Sistema

- **Total de agentes**: {status['total_agents']}/{status['max_agents']}
- **Agente actual**: {self.current_agent_id or 'Ninguno'}

### Distribución por Estado
{chr(10).join(f"- {k}: {v}" for k, v in status['status_breakdown'].items())}
"""
    
    def _delete_agent(self, agent_id: str) -> str:
        """Delete an agent."""
        agent_id = agent_id.strip()
        
        if not agent_id:
            return "Especifica el ID del agente"
        
        if self.agent_manager.unregister_agent(agent_id):
            if self.current_agent_id == agent_id:
                self.current_agent_id = None
            return f"✓ Agente {agent_id} eliminado"
        else:
            return f"Agente no encontrado: {agent_id}"


async def main():
    """Main entry point for the CLI bot."""
    bot = CLIBot()
    await bot.start()


if __name__ == "__main__":
    asyncio.run(main())
