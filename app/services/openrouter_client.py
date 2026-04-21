import httpx

from app.core.config import settings
from app.core.errors import ExternalServiceError


class OpenRouterClient:
    """Клиент для отправки запросов в OpenRouter."""

    def __init__(self) -> None:
        self._base_url = settings.openrouter_base_url.rstrip("/")
        self._api_key = settings.openrouter_api_key
        self._model = settings.openrouter_model
        self._site_url = settings.openrouter_site_url
        self._app_name = settings.openrouter_app_name

    def _headers(self) -> dict[str, str]:
        """Собирает HTTP-заголовки для OpenRouter."""

        return {
            "Authorization": f"Bearer {self._api_key}",
            "HTTP-Referer": self._site_url,
            "X-Title": self._app_name,
        }

    async def create_chat_completion(
        self,
        *,
        messages: list[dict[str, str]],
        temperature: float,
    ) -> str:
        """Отправляет запрос в модель и возвращает текст ответа."""

        if not self._api_key:
            raise ExternalServiceError("OpenRouter API key is not configured.")

        payload = {
            "model": self._model,
            "messages": messages,
            "temperature": temperature,
        }

        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(
                    f"{self._base_url}/chat/completions",
                    headers=self._headers(),
                    json=payload,
                )
        except httpx.HTTPError as exc:
            raise ExternalServiceError("Failed to reach OpenRouter.") from exc

        if response.is_error:
            raise ExternalServiceError(
                f"OpenRouter request failed with status {response.status_code}: {response.text}"
            )

        data = response.json()
        try:
            content = data["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError) as exc:
            raise ExternalServiceError("OpenRouter returned an unexpected response format.") from exc

        if isinstance(content, str):
            return content

        if isinstance(content, list):
            return "\n".join(
                chunk.get("text", "")
                for chunk in content
                if isinstance(chunk, dict) and chunk.get("text")
            ).strip()

        raise ExternalServiceError("OpenRouter returned unsupported message content.")
