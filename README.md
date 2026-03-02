# Fast-API-Feed-Project
Repository for demonstration purpose, to show what i'm learning about FastAPI. Where the objective is build a full Feed Application with all the necessary authentication, backend and frontend.

##Project Setup & Install:
uv - Rust-based Python package and project manager (install)
* Create a new uv project 
*Add the dependecies

file .env
* store sensitive data, credencial, tokens and keys for the application

imagekit.io
* setup the imagekit.ai environment variables

##FastAPI:
* Create the CRUD methods
* Test the local server using uvicorn
    
Docs endpoint(/docs) for endpoint tests:
* Just go to: localhost:8000/docs

Create basics get test:
get_posts and get_posts_by_id

    text_posts = {1: {"title": "New Post","content": "cool test post"}}

    @app.get("/posts")
    def get_all_posts():
        return text_posts

    @app.get("/posts/{id}")
        def get_posts_by_id(id: int):
        if id not in text_posts:
            raise HTTPException(status_code=404, detail="Post not found")
        return text_posts.get(id)

FastAPI use data validation to check the parameter is valid:
    @app.get("/posts")
        def get_all_posts(limit: int):
        if limit:
            return list(text_posts.values())[:limit]
        return text_posts