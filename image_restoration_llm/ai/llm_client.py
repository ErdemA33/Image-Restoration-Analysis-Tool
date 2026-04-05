from openai import OpenAI
from config import OPENAI_API_KEY, LLM_MODEL


class LLMClient:
    """
    OpenAI LLM istemcisi.
    Sadece API çağrısını yapar.
    """

    def __init__(self, api_key: str | None = None, model: str | None = None):
        self.api_key = api_key or OPENAI_API_KEY
        self.model = model or LLM_MODEL

        if not self.api_key:
            raise ValueError("OPENAI_API_KEY bulunamadı. .env dosyasını kontrol et.")

        self.client = OpenAI(api_key=self.api_key)

    def ask(self, prompt: str) -> str:
        """
        LLM'e prompt gönderir ve raw metin çıktıyı döner.
        """
        try:
            response = self.client.responses.create(
                model=self.model,
                input=prompt,
                temperature=0.2
            )

            return response.output_text

        except Exception as e:
            print("LLM API Hatası:", e)
            raise


# -------------------------------------------------
# Singleton helper
# -------------------------------------------------

_client_instance = None


def ask_llm(prompt: str) -> str:
    global _client_instance

    if _client_instance is None:
        _client_instance = LLMClient()

    return _client_instance.ask(prompt)