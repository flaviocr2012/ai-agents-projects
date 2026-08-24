import sys
import os

# Adicionar src ao path
src_path = os.path.join(os.path.dirname(__file__), 'src')
sys.path.insert(0, src_path)

from agents import MemoryAgent, WeatherAgent, FAQAgent

def test_memory_agent():
    """Testa o agente de memória"""
    print("\n" + "="*50)
    print("🧪 TESTE 1: MEMORY AGENT")
    print("="*50)

    memory = MemoryAgent()

    # Armazenar dados
    print("\n📝 Armazenando dados...")
    memory.store("nome", "João Silva")
    memory.store("cidade", "São Paulo")
    memory.store("ultima_busca", "clima")

    # Recuperar dados
    print("\n🔍 Recuperando dados...")
    print(f"   Nome: {memory.recall('nome')}")
    print(f"   Cidade: {memory.recall('cidade')}")
    print(f"   Última busca: {memory.recall('ultima_busca')}")

    # Mostrar tudo
    print(f"\n📋 Memória completa: {memory.recall()}")

    # Testar chave que não existe
    print(f"\n🔍 Buscando chave inexistente: {memory.recall('inexistente')}")

    print("\n✅ Memory Agent testado com sucesso!")
    return memory

def test_weather_agent():
    """Testa o agente de clima"""
    print("\n" + "="*50)
    print("🧪 TESTE 2: WEATHER AGENT")
    print("="*50)

    # Configurar API Key
    WEATHER_API_KEY = "5200b6b2659105f2135354ee6cfcdc15"

    # Criar agente com memória
    memory = MemoryAgent()
    weather = WeatherAgent(WEATHER_API_KEY, memory)

    # Testar com São Paulo
    print("\n🌤️ Buscando clima para São Paulo...")
    clima = weather.get_weather("São Paulo")
    print(weather.format_weather(clima))

    # Testar com outra cidade
    print("\n🌤️ Buscando clima para Rio de Janeiro...")
    clima = weather.get_weather("Rio de Janeiro")
    print(weather.format_weather(clima))

    # Testar cidade inválida
    print("\n🌤️ Buscando clima para cidade inválida...")
    clima = weather.get_weather("CidadeInexistente123")
    print(weather.format_weather(clima))

    print("\n✅ Weather Agent testado com sucesso!")
    return weather

def test_faq_agent():
    """Testa o agente FAQ"""
    print("\n" + "="*50)
    print("🧪 TESTE 3: FAQ AGENT")
    print("="*50)

    # CORRIGIDO: Passar o caminho do PDF
    faq = FAQAgent(pdf_path="data/The-Daily-Dish-FAQ.pdf")

    # Lista de perguntas para testar
    perguntas = [
        "Como fazer um pedido?",
        "Qual o horário de funcionamento?",
        "Como cancelar um pedido?",
        "Quais formas de pagamento?",
        "O que é o Daily Dish?",
    ]

    print("\n📚 Testando perguntas do FAQ:")
    for pergunta in perguntas:
        print(f"\n❓ {pergunta}")
        resposta = faq.search(pergunta)
        if resposta and len(resposta) > 0:
            print(f"📖 {resposta[:200]}...")
        else:
            print("⚠️ Sem resposta")

    print("\n✅ FAQ Agent testado com sucesso!")
    return faq

def test_integracao():
    """Testa a integração entre todos os agentes"""
    print("\n" + "="*50)
    print("🧪 TESTE 4: INTEGRAÇÃO ENTRE AGENTES")
    print("="*50)

    # Criar agentes com memória compartilhada
    WEATHER_API_KEY = "5200b6b2659105f2135354ee6cfcdc15"

    print("\n🔗 Criando agentes com memória compartilhada...")
    memory = MemoryAgent()
    weather = WeatherAgent(WEATHER_API_KEY, memory)

    # CORRIGIDO: Passar pdf_path explicitamente
    faq = FAQAgent(pdf_path="data/The-Daily-Dish-FAQ.pdf", memory_agent=memory)

    # 1. Buscar clima e armazenar na memória
    print("\n1️⃣ Buscando clima para São Paulo...")
    clima = weather.get_weather("São Paulo")
    print(weather.format_weather(clima))

    # 2. Perguntar ao FAQ sobre pedidos
    print("\n2️⃣ Perguntando sobre pedidos...")
    resposta = faq.search("Como fazer um pedido?")
    if resposta:
        print(f"📖 {resposta[:200]}...")
    else:
        print("⚠️ Sem resposta")

    # 3. Perguntar sobre horário
    print("\n3️⃣ Perguntando sobre horário...")
    resposta = faq.search("Qual o horário de funcionamento?")
    if resposta:
        print(f"📖 {resposta[:200]}...")
    else:
        print("⚠️ Sem resposta")

    # 4. Verificar o que está na memória
    print("\n4️⃣ Verificando memória compartilhada:")
    print(f"   📝 Itens na memória: {len(memory)}")

    if len(memory) > 0:
        print("\n   📋 Últimos itens armazenados:")
        for key in list(memory.recall().keys())[-3:]:
            value = memory.recall(key)
            if isinstance(value, dict):
                print(f"   • {key}: {value.get('name', '...')}")
            else:
                print(f"   • {key}: {str(value)[:50]}...")

    print("\n✅ Integração testada com sucesso!")

def main():
    """Função principal de teste"""
    print("🚀 INICIANDO TESTES DOS AGENTES")
    print("="*50)

    try:
        # Testar cada agente
        test_memory_agent()
        test_weather_agent()
        test_faq_agent()
        test_integracao()

        print("\n" + "="*50)
        print("✅ TODOS OS TESTES CONCLUÍDOS COM SUCESSO!")
        print("="*50)

    except Exception as e:
        print(f"\n❌ Erro durante os testes: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()