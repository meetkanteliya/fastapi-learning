from fastapi import Request

def register_middleware(app):

    @app.middleware("http")
    async def simple_middleware(request: Request, call_next):
        print("👉 Middleware: Request received")
        print("URL:", request.url)

        response = await call_next(request)

        print("👉 Middleware: Response sent")
        return response
