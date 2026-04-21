from app.db.models import ChatMessage
from app.repositories.chat_messages import ChatMessagesRepository
from app.services.openrouter_client import OpenRouterClient


class ChatUseCase:
    """Бизнес-логика общения с LLM и истории чата."""

    def __init__(
        self,
        chat_messages_repository: ChatMessagesRepository,
        openrouter_client: OpenRouterClient,
    ) -> None:
        self._chat_messages_repository = chat_messages_repository
        self._openrouter_client = openrouter_client

    async def ask(
        self,
        *,
        user_id: int,
        prompt: str,
        system: str | None,
        max_history: int,
        temperature: float,
    ) -> str:
        """Формирует контекст, вызывает модель и сохраняет диалог."""

        messages: list[dict[str, str]] = []

        if system:
            messages.append({"role": "system", "content": system})

        history = await self._chat_messages_repository.get_recent_messages(user_id, max_history)
        messages.extend(
            {"role": message.role, "content": message.content}
            for message in history
        )
        messages.append({"role": "user", "content": prompt})

        await self._chat_messages_repository.add_message(
            user_id=user_id,
            role="user",
            content=prompt,
        )

        answer = await self._openrouter_client.create_chat_completion(
            messages=messages,
            temperature=temperature,
        )

        await self._chat_messages_repository.add_message(
            user_id=user_id,
            role="assistant",
            content=answer,
        )
        return answer

    async def get_history(self, *, user_id: int) -> list[ChatMessage]:
        """Возвращает историю сообщений пользователя."""

        return await self._chat_messages_repository.get_history(user_id)

    async def clear_history(self, *, user_id: int) -> None:
        """Очищает историю сообщений пользователя."""

        await self._chat_messages_repository.delete_history(user_id)
