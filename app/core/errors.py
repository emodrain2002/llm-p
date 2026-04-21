class AppError(Exception):
    """Базовая доменная ошибка приложения."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class ConflictError(AppError):
    """Ошибка конфликта данных."""

    pass


class UnauthorizedError(AppError):
    """Ошибка аутентификации."""

    pass


class ForbiddenError(AppError):
    """Ошибка доступа к ресурсу."""

    pass


class NotFoundError(AppError):
    """Ошибка отсутствия сущности."""

    pass


class ExternalServiceError(AppError):
    """Ошибка внешнего сервиса."""

    pass
