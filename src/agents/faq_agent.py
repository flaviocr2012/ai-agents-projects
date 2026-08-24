# src/agents/faq_agent.py
import os
import re
from PyPDF2 import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from .memory_agent import MemoryAgent

class FAQAgent:
    def __init__(self, pdf_path=None, memory_agent=None):
        if pdf_path is None:
            pdf_path = "data/The-Daily-Dish-FAQ.pdf"

        self.pdf_path = pdf_path
        self.memory = memory_agent
        self.text = ""
        self.paragraphs = []
        self.vectorizer = None
        self.doc_vectors = None

        self._load_pdf()

    def _load_pdf(self):
        """Carrega e prepara o PDF para busca"""
        if not os.path.exists(self.pdf_path):
            print(f"❌ PDF não encontrado: {self.pdf_path}")
            return

        try:
            reader = PdfReader(self.pdf_path)
            text = ""
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

            self.text = text

            # MÉTODO MELHORADO: Extrair perguntas individuais
            paragraphs = self._extract_questions(text)

            # Se não encontrou perguntas, usar método alternativo
            if len(paragraphs) < 3:
                print(f"⚠️ Encontrados apenas {len(paragraphs)} parágrafos. Tentando método alternativo...")
                # Dividir por linhas com números
                paragraphs = self._split_by_numbers(text)

            # Se ainda assim tiver poucos, dividir por linhas em branco
            if len(paragraphs) < 3:
                paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]

            # Filtrar parágrafos muito curtos
            paragraphs = [p for p in paragraphs if len(p) > 20]

            self.paragraphs = paragraphs

            # Criar sistema de busca
            if paragraphs and len(paragraphs) > 1:
                self.vectorizer = TfidfVectorizer(
                    max_features=1000,
                    stop_words=None,
                    ngram_range=(1, 2)
                )
                self.doc_vectors = self.vectorizer.fit_transform(paragraphs)
                print(f"✅ FAQ carregado com sucesso!")
                print(f"   📊 Páginas: {len(reader.pages)}")
                print(f"   📝 Parágrafos: {len(paragraphs)}")
                print(f"   📄 Tamanho: {len(text)} caracteres")

                # Mostrar os primeiros parágrafos
                print("\n📋 PRIMEIROS PARÁGRAFOS:")
                for i, p in enumerate(paragraphs[:3], 1):
                    print(f"   {i}. {p[:80]}...")
            else:
                print(f"⚠️ Poucos parágrafos encontrados: {len(paragraphs)}")
                print("   Verifique o formato do PDF")

        except Exception as e:
            print(f"❌ Erro ao carregar PDF: {e}")
            import traceback
            traceback.print_exc()

    def _extract_questions(self, text):
        """Extrai perguntas individuais do texto"""
        # Padrão: perguntas numeradas (1., 2., etc)
        pattern1 = r'(\d+\.\s*[A-ZÇÃÕÁÉÍÓÚÂÊÎÔÛÀ ]+[?]?.*?)(?=\d+\.|$)'
        matches = re.findall(pattern1, text, re.DOTALL)

        if matches and len(matches) > 1:
            return [m.strip() for m in matches if m.strip()]

        # Padrão: perguntas em maiúsculas com ?
        pattern2 = r'([A-ZÇÃÕÁÉÍÓÚÂÊÎÔÛÀ ]+[?]\s*.*?)(?=[A-ZÇÃÕÁÉÍÓÚÂÊÎÔÛÀ ]+[?]|$)'
        matches = re.findall(pattern2, text, re.DOTALL)

        if matches and len(matches) > 1:
            return [m.strip() for m in matches if m.strip()]

        # Padrão: qualquer pergunta com ?
        pattern3 = r'([^.!?]*[?][^.!?]*[.!?])'
        matches = re.findall(pattern3, text)

        if matches and len(matches) > 1:
            return [m.strip() for m in matches if m.strip()]

        # Fallback: dividir por linhas em branco
        return [p.strip() for p in text.split('\n\n') if p.strip()]

    def _split_by_numbers(self, text):
        """Divide o texto por números (1., 2., etc)"""
        # Encontrar todas as ocorrências de números
        parts = re.split(r'(\d+\.\s*)', text)
        result = []
        current = ""

        for part in parts:
            if re.match(r'\d+\.\s*', part):
                if current:
                    result.append(current.strip())
                current = part
            else:
                current += part

        if current:
            result.append(current.strip())

        return result

    def search(self, query):
        """Busca a melhor resposta para uma pergunta"""
        if not self.text or not self.paragraphs:
            return "❌ PDF não carregado."

        if self.vectorizer is None or self.doc_vectors is None:
            return "❌ Sistema de busca não inicializado."

        try:
            # Vetorizar a pergunta
            query_vector = self.vectorizer.transform([query])

            # Calcular similaridade
            similarities = cosine_similarity(query_vector, self.doc_vectors).flatten()

            # Encontrar o melhor resultado
            best_idx = similarities.argmax()
            best_score = similarities[best_idx]

            # Verificar se a similaridade é alta o suficiente
            if best_score < 0.05:
                return "❓ Não encontrei informações sobre isso no FAQ."

            # Retornar o melhor resultado
            return self.paragraphs[best_idx]

        except Exception as e:
            return f"❌ Erro na busca: {e}"

    def get_stats(self):
        """Retorna estatísticas do FAQ"""
        return {
            "pdf_path": self.pdf_path,
            "exists": os.path.exists(self.pdf_path),
            "total_chars": len(self.text),
            "total_paragraphs": len(self.paragraphs),
        }