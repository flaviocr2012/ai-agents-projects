# interactive.py
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from agents import MemoryAgent, WeatherAgent, FAQAgent

def main():
    print("💬 SISTEMA MULTI-AGENTE - MODO INTERATIVO")
    print("="*50)
    print("\n📝 Comandos:")
    print("   • clima [cidade]  - Buscar clima")
    print("   • pergunta [texto] - Perguntar ao FAQ")
    print("   • memoria          - Ver memória")
    print("   • sair             - Sair")
    print("="*50)

    # Configurar agentes
    WEATHER_API_KEY = "5200b6b2659105f2135354ee6cfcdc15"
    memory = MemoryAgent()
    weather = WeatherAgent(WEATHER_API_KEY, memory)
    faq = FAQAgent(pdf_path="data/The-Daily-Dish-FAQ.pdf", memory_agent=memory)

    print("\n✅ Agentes prontos!\n")

    while True:
        try:
            comando = input("🔍 Você: ").strip()

            if not comando:
                continue

            if comando.lower() in ['sair', 'exit', 'quit']:
                print("👋 Até logo!")
                break

            if comando.lower().startswith('clima'):
                cidade = comando[5:].strip()
                if not cidade:
                    cidade = "São Paulo"
                print(f"\n🌤️ Buscando clima para {cidade}...")
                clima = weather.get_weather(cidade)
                print(weather.format_weather(clima))

            elif comando.lower().startswith('pergunta'):
                pergunta = comando[8:].strip()
                if not pergunta:
                    print("⚠️ Digite: pergunta [texto]")
                    continue
                print(f"\n📚 Buscando: {pergunta}")
                resposta = faq.search(pergunta)
                print(f"📖 {resposta}")

            elif comando.lower() in ['memoria', 'memória']:
                print("\n📋 CONTEÚDO DA MEMÓRIA:")
                if len(memory) == 0:
                    print("   📭 Memória vazia")
                else:
                    for key, value in memory.recall().items():
                        if isinstance(value, dict):
                            print(f"   • {key}: {value.get('name', '...')}")
                        else:
                            print(f"   • {key}: {str(value)[:80]}")

            else:
                # Tentar como pergunta automática
                print(f"\n📚 Buscando: {comando}")
                resposta = faq.search(comando)
                print(f"📖 {resposta}")

        except KeyboardInterrupt:
            print("\n👋 Até logo!")
            break
        except Exception as e:
            print(f"❌ Erro: {e}")

if __name__ == "__main__":
    main()