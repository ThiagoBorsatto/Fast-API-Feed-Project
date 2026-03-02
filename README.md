# Fast-API-Feed-Project
Repository for demonstration purpose, to show what i'm learning about FastAPI. Where the objective is build a full Feed Application with all the necessary authentication, backend and frontend.

## Project Setup & Install:
uv - Rust-based Python package and project manager (install)
* Create a new uv project 
*Add the dependecies

file .env
* store sensitive data, credencial, tokens and keys for the application

imagekit.io
* setup the imagekit.ai environment variables

## FastAPI Test:
* Create the CRUD methods
* Run the local server if the command: uv run .\main.py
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

Let FastAPI handle the function's output type:
    response_model=PostResponse

    @app.post("/posts", response_model=PostResponse)
        def create_post(post: PostCreate):
        new_post = {"title": post.title, "content": post.content}
        text_posts[max(text_posts.keys()) + 1] = new_post
        return new_post

## DataBase Connection
Setup the tools for use the database
    from collections.abc import AsyncGenerator
    import uuid

    from sqlalchemy import Column, String, Text, DateTime, ForeignKey
    from sqlalchemy.dialects.postgresql import UUID
    from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
    from sqlalchemy.orm import DeclarativeBase, relationship

Create the Database Structure
    class Post(DeclarativeBase):
    __tablename__ = "posts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    caption = Column(Text)
    url = Column(String, nullable=False)
    file_type = Column(String, nullable=False)
    file_name = Column(String, nullable=False)
    created_at = Column(String, default=datetime.utcnow)

## FastAPI Feed App
