"""
Agente de Clima - Responsável por obter informações meteorológicas.
"""
import requests
from typing import Dict, Optional, Any
from datetime import datetime
from .memory_agent import MemoryAgent


class WeatherAgent:
    """
    Agente especializado em consultar e processar dados climáticos.

    Attributes:
        api_key (str): Chave da API do OpenWeatherMap.
        memory (MemoryAgent): Agente de memória compartilhada.
        base_url (str): URL base da API.
    """

    def __init__(self, api_key: str, memory_agent: Optional[MemoryAgent] = None):
        """
        Inicializa o agente de clima.

        Args:
            api_key (str): Chave da API do OpenWeatherMap.
            memory_agent (MemoryAgent): Agente de memória compartilhada.
        """
        self.api_key = api_key
        self.memory = memory_agent
        self.base_url = "http://api.openweathermap.org/data/2.5/weather"
        self._cache = {}  # Cache local para evitar chamadas repetidas

    def get_weather(self, city: str, force_refresh: bool = False) -> Dict[str, Any]:
        """
        Obtém dados climáticos para uma cidade.

        Args:
            city (str): Nome da cidade.
            force_refresh (bool): Força atualização mesmo se tiver cache.

        Returns:
            Dict: Dados climáticos ou erro.
        """
        # Verificar cache local
        if not force_refresh and city in self._cache:
            return self._cache[city]

        # Verificar memória compartilhada
        if self.memory and not force_refresh:
            cached = self.memory.recall(f"weather_{city}")
            if cached and cached != f"❌ Chave 'weather_{city}' não encontrada":
                self._cache[city] = cached
                return cached

        # Fazer requisição à API
        params = {
            'q': city,
            'appid': self.api_key,
            'units': 'metric',
            'lang': 'pt_br'
        }

        try:
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()

            # Salvar no cache
            self._cache[city] = data

            # Salvar na memória compartilhada
            if self.memory:
                self.memory.store(f"weather_{city}", data)
                # Salvar também a temperatura para comparação
                temp = data['main']['temp']
                self.memory.store(f"weather_temp_{city}", temp)
                self.memory.store(f"weather_time_{city}", datetime.now().isoformat())

            return data

        except requests.exceptions.Timeout:
            return {"error": "Tempo limite da requisição excedido"}
        except requests.exceptions.ConnectionError:
            return {"error": "Erro de conexão com a API"}
        except requests.exceptions.HTTPError as e:
            if response.status_code == 404:
                return {"error": f"Cidade '{city}' não encontrada"}
            elif response.status_code == 401:
                return {"error": "Chave API inválida"}
            return {"error": f"Erro HTTP: {e}"}
        except Exception as e:
            return {"error": f"Erro inesperado: {e}"}

    def format_weather(self, data: Dict[str, Any]) -> str:
        """
        Formata os dados climáticos para exibição.

        Args:
            data (Dict): Dados climáticos da API.

        Returns:
            str: Mensagem formatada.
        """
        if "error" in data:
            return f"❌ {data['error']}"

        try:
            city = data.get('name', 'Cidade não encontrada')
            country = data.get('sys', {}).get('country', '')
            temp = data['main']['temp']
            feels_like = data['main']['feels_like']
            temp_min = data['main']['temp_min']
            temp_max = data['main']['temp_max']
            desc = data['weather'][0]['description']
            humidity = data['main']['humidity']
            wind_speed = data['wind']['speed']
            pressure = data['main']['pressure']

            # Verificar se tem dados históricos
            comparison = ""
            if self.memory:
                old_temp = self.memory.recall(f"weather_temp_{city}")
                if old_temp and old_temp != f"❌ Chave 'weather_temp_{city}' não encontrada":
                    diff = temp - old_temp
                    if abs(diff) > 0.1:
                        change = "aumentou" if diff > 0 else "diminuiu"
                        comparison = f"\n📊 Comparação: {change} {abs(diff):.1f}°C desde a última consulta"

            formatted = f"""
╔{'═' * 50}╗
║ {'🌤️  WEATHER REPORT':^48} ║
╠{'═' * 50}╣
║ 📍 Local: {f'{city}, {country}':<41} ║
║ 🌡️ Temperatura: {temp:>3}°C (sensação: {feels_like:>3}°C) ║
║ 📊 Min/Max: {temp_min:>3}°C / {temp_max:>3}°C ║
║ 📝 Condição: {desc:<38} ║
║ 💧 Umidade: {humidity:>3}% ║
║ 💨 Vento: {wind_speed:>4} m/s ║
║ 📊 Pressão: {pressure:>4} hPa ║{comparison}
╚{'═' * 50}╝
"""
            return formatted

        except KeyError as e:
            return f"❌ Dados climáticos incompletos: {e}"
        except Exception as e:
            return f"❌ Erro ao formatar dados: {e}"

    def get_weather_with_context(self, city: str) -> str:
        """
        Obtém e formata o clima com contexto histórico.

        Args:
            city (str): Nome da cidade.

        Returns:
            str: Clima formatado com contexto.
        """
        data = self.get_weather(city)
        return self.format_weather(data)

    def get_multiple_cities(self, cities: list) -> Dict[str, str]:
        """
        Obtém o clima para múltiplas cidades.

        Args:
            cities (list): Lista de nomes de cidades.

        Returns:
            Dict: Dicionário com cidade e clima formatado.
        """
        results = {}
        for city in cities:
            results[city] = self.get_weather_with_context(city)
        return results

    def clear_cache(self) -> None:
        """Limpa o cache local."""
        self._cache.clear()