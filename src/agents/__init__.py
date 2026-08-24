"""
Pacote de agentes para o sistema multi-agente.
"""
# src/agents/__init__.py
from .memory_agent import MemoryAgent
from .weather_agent import WeatherAgent
from .faq_agent import FAQAgent

__all__ = ['MemoryAgent', 'WeatherAgent', 'FAQAgent']