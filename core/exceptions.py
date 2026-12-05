# Custom domain errors mapped cleanly to http response
from fastapi import FastAPI, status, Request
from fastapi.responses import JSONResponse

# Base Customer Error
class AppError(Exception):
    def __init__(self, message : str, status_code :int = status.HTTP_500_INTERNAL_SERVER_ERROR):
        self.message = message
        if status_code is not None:
            self.status_code = status_code
        super().__init__(message)

class UnsupportedFileError(AppError):
    def __init__(self, message:str):
        super().__init__(message, status_code=status.HTTP_400_BAD_REQUEST)

class IngestionError(AppError):
    def __init__(self, message:str):
        super().__init__(message, status_code=status.HTTP_400_BAD_REQUEST)

class ConfigurationError(AppError):
    def __init__(self, message:str):
        super().__init__(message, status_code = status.HTTP_500_INTERNAL_SERVER_ERROR)


# Global FastAPI handler
def register_exception_handler(app:FastAPI) -> None:
    @app.exception_handler(AppError)
    async def app_error_handler(_:Request , exe :AppError) -> JSONResponse:
        return JSONResponse(
            status_code=exe.status_code,
            content={"error":exe.__class__.__name__, "detail":exe.message},
        )


