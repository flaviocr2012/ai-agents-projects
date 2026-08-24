"""
Agente de Memória - Responsável por armazenar e recuperar informações.
"""
from typing import Any, Dict, Optional


class MemoryAgent:
    """
    Agente especializado em gerenciar memória compartilhada entre agentes.

    Attributes:
        memory (Dict): Dicionário que armazena os dados em memória.
    """

    def __init__(self):
        """Inicializa o agente com um dicionário vazio."""
        self.memory: Dict[str, Any] = {}
        self._history = []  # Para rastrear alterações

    def store(self, key: str, value: Any) -> str:
        """
        Armazena uma informação na memória.

        Args:
            key (str): Chave para identificar a informação.
            value (Any): Valor a ser armazenado.

        Returns:
            str: Mensagem de confirmação.
        """
        self.memory[key] = value
        self._history.append(f"STORED: {key} = {value}")
        return f"✅ Informação armazenada: {key}"

    def recall(self, key: Optional[str] = None) -> Any:
        """
        Recupera uma informação da memória.

        Args:
            key (Optional[str]): Chave específica ou None para toda memória.

        Returns:
            Any: Valor armazenado ou dicionário completo.
        """
        if key:
            return self.memory.get(key, f"❌ Chave '{key}' não encontrada")
        return self.memory

    def update(self, key: str, value: Any) -> str:
        """
        Atualiza uma informação existente.

        Args:
            key (str): Chave a ser atualizada.
            value (Any): Novo valor.

        Returns:
            str: Mensagem de confirmação.
        """
        if key in self.memory:
            old_value = self.memory[key]
            self.memory[key] = value
            self._history.append(f"UPDATED: {key} = {old_value} -> {value}")
            return f"✅ Informação atualizada: {key}"
        return self.store(key, value)

    def delete(self, key: str) -> str:
        """
        Remove uma informação da memória.

        Args:
            key (str): Chave a ser removida.

        Returns:
            str: Mensagem de confirmação.
        """
        if key in self.memory:
            del self.memory[key]
            self._history.append(f"DELETED: {key}")
            return f"🗑️ Informação removida: {key}"
        return f"❌ Chave '{key}' não encontrada"

    def clear(self) -> str:
        """Limpa toda a memória."""
        self.memory.clear()
        self._history.append("CLEARED: All memory")
        return "🗑️ Memória completamente limpa"

    def get_history(self) -> list:
        """
        Retorna o histórico de operações.

        Returns:
            list: Histórico de alterações na memória.
        """
        return self._history

    def show_all(self) -> str:
        """
        Mostra todo o conteúdo da memória formatado.

        Returns:
            str: Representação formatada da memória.
        """
        if not self.memory:
            return "📭 Memória vazia"

        result = "📋 CONTEÚDO DA MEMÓRIA:\n"
        result += "=" * 40 + "\n"
        for key, value in self.memory.items():
            result += f"  • {key}: {value}\n"
        result += "=" * 40
        return result

    def __len__(self) -> int:
        """Retorna o número de itens na memória."""
        return len(self.memory)

    def __contains__(self, key: str) -> bool:
        """Verifica se uma chave existe na memória."""
        return key in self.memory