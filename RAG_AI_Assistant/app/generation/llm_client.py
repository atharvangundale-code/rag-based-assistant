
import requests

from app.core.config import settings


class OllamaClient:

    def __init__(self):
        self.base_url = settings.OLLAMA_BASE_URL.rstrip("/")
        self.model = settings.OLLAMA_MODEL

    def generate(self, prompt: str) -> str:

        url = f"{self.base_url}/api/generate"

        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.2
            }
        }

        try:
            response = requests.post(
                url,
                json=payload,
                timeout=180
            )

            response.raise_for_status()

            result = response.json()
            return result["response"].strip()

        except requests.exceptions.ConnectionError:
            raise RuntimeError(
                "Cannot connect to Ollama. "
                "Make sure Ollama is running."
            )

        except requests.exceptions.Timeout:
            raise RuntimeError(
                "Ollama request timed out."
            )

        except requests.exceptions.HTTPError as error:
            raise RuntimeError(
                f"Ollama API error: {error}"
            )

        except (KeyError, ValueError) as error:
            raise RuntimeError(
                f"Invalid Ollama response: {error}"
            )


ollama_client = OllamaClient()
