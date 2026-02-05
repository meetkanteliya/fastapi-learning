from fastapi.middleware.cors import CORSMiddleware

def register_cors(app):
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:3000"],  # frontend URL
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
