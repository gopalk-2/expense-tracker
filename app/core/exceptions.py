class AppException(Exception):
    code = "APPLICATION_ERROR"
    message = "An application error occurred"

    def __init__(self, message: str | None = None):
        self.message = message or self.message
        super().__init__(self.message)


class EmailAlreadyExistsError(AppException):
    code = "EMAIL_ALREADY_EXISTS"
    message = "An account with this email already exists"

class InvalidCredentialsError(AppException):

    code = "INVALID_CREDENTIALS"

    message = "Invalid email or password"