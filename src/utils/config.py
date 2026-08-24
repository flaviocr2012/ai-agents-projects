"""
Configurações do projeto e variáveis de ambiente.
"""
import os
from dotenv import load_dotenv


def load_config():
    """
    Carrega as configurações do arquivo .env.

    Returns:
        Dict: Dicionário com as configurações.
    """
    load_dotenv()

    config = {
        "WEATHER_API_KEY": os.getenv("WEATHER_API_KEY", ""),
        "PDF_PATH": os.getenv("PDF_PATH", "data/The-Daily-Dish-FAQ.pdf"),
        "DEFAULT_CITY": os.getenv("DEFAULT_CITY", "São Paulo"),
    }

    if not config["WEATHER_API_KEY"]:
        print("⚠️ WEATHER_API_KEY não encontrada no arquivo .env")
        print("   Use: WEATHER_API_KEY=sua_chave_aqui")

    return config