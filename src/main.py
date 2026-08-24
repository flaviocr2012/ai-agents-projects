"""
Sistema Multi-Agente - Ponto de entrada principal.
"""
import sys
import os

# Adicionar src ao path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agents import MemoryAgent, WeatherAgent, FAQAgent
from utils.config import load_config


class MultiAgentSystem:
    """
    Sistema que coordena todos os agentes.
    """

    def __init__(self):
        """Inicializa o sistema com todos os agentes."""
        # Carregar configurações
        self.config = load_config()

        # Criar agentes
        self.memory = MemoryAgent()
        self.weather = WeatherAgent(
            self.config["WEATHER_API_KEY"],
            self.memory
        )
        self.faq = FAQAgent(
            self.config["PDF_PATH"],
            self.memory
        )

        print("🚀 Sistema Multi-Agente Inicializado!")
        print(f"📚 Agentes disponíveis: {len(self.get_agent_names())}")

    def get_agent_names(self) -> list:
        """Retorna os nomes dos agentes disponíveis."""
        return ["memory", "weather", "faq"]

    def process_query(self, query: str) -> str:
        """
        Processa uma consulta e direciona para o agente apropriado.

        Args:
            query (str): Consulta do usuário.

        Returns:
            str: Resposta do agente.
        """
        query_lower = query.lower()

        # Detecta intenção
        if any(word in query_lower for word in ['clima', 'tempo', 'temperatura', 'chuva']):
            # Extrair cidade
            cities = ['são paulo', 'rio de janeiro', 'belo horizonte', 'salvador', 'porto alegre']
            city = None
            for c in cities:
                if c in query_lower:
                    city = c
                    break

            if not city:
                city = self.config.get("DEFAULT_CITY", "São Paulo")

            return self.weather.get_weather_with_context(city)

        elif any(word in query_lower for word in ['faq', 'pergunta', 'dúvida', 'ajuda']):
            return self.faq.search(query)

        else:
            # Verificar se é uma pergunta para o FAQ
            return self.faq.search(query)

    def interactive_mode(self):
        """Modo interativo para testar os agentes."""
        print("\n" + "="*60)
        print("💬 SISTEMA MULTI-AGENTE - MODO INTERATIVO")
        print("="*60)
        print("Pergunte sobre:")
        print("  • Clima: 'Qual o clima em São Paulo?'")
        print("  • FAQ: 'Como fazer um pedido?'")
        print("  • Digite 'sair' para encerrar\n")

        while True:
            try:
                query = input("\n🔍 Você: ").strip()
                if query.lower() in ['sair', 'exit', 'quit']:
                    print("👋 Até logo!")
                    break

                if not query:
                    continue

                print("\n🤖 Agente: ", end="")
                response = self.process_query(query)
                print(response)

            except KeyboardInterrupt:
                print("\n👋 Até logo!")
                break
            except Exception as e:
                print(f"❌ Erro: {e}")

    def show_stats(self):
        """Mostra estatísticas do sistema."""
        print("\n📊 ESTATÍSTICAS DO SISTEMA")
        print("="*40)
        print(f"📚 Tamanho da memória: {len(self.memory)} itens")
        print(f"📄 FAQ carregado: {len(self.faq.text)} caracteres")
        print(f"📋 FAQ parágrafos: {len(self.faq.paragraphs)}")

        # Estatísticas do PDF
        stats = self.faq.get_stats()
        print(f"📊 PDF tamanho: {stats['pdf_size']} bytes")
        print(f"📝 Total palavras: {stats['total_words']}")


def main():
    """Função principal."""
    print("🌟 INICIANDO SISTEMA MULTI-AGENTE 🌟")
    print("="*60)

    # Criar sistema
    system = MultiAgentSystem()

    # Mostrar estatísticas
    system.show_stats()

    # Teste rápido
    print("\n🧪 TESTE RÁPIDO DOS AGENTES")
    print("="*40)

    # Teste do Weather Agent
    print("\n1️⃣ Testando Weather Agent...")
    print(system.weather.get_weather_with_context("São Paulo"))

    # Teste do FAQ Agent
    print("\n2️⃣ Testando FAQ Agent...")
    print(system.faq.search("Como fazer um pedido?"))

    # Teste do Memory Agent
    print("\n3️⃣ Testando Memory Agent...")
    system.memory.store("test_user", "João")
    print(f"Usuário armazenado: {system.memory.recall('test_user')}")

    # Iniciar modo interativo
    print("\n" + "="*60)
    system.interactive_mode()


if __name__ == "__main__":
    main()