from fastapi import FastAPI, HTTPException
from app.schemas import PostCreate, PostResponse
from app.db import Post, create_db_and_tables, get_async_session
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

#CRUD methods
# Example:
#   @app.get("/hello-word")
#   def hello_world():
#       return {"message": "Hello World"} #JSON -> Javascript Object Notation

text_posts = {
  1: {"title": "New Post", "content": "cool test post"},
  2: {"title": "Morning Update", "content": "Just grabbed a coffee and ready to work."},
  3: {"title": "Tech Review", "content": "The new UI feels much snappier than the last version."},
  4: {"title": "Travel Logs", "content": "Exploring the hidden gems of the Pacific Northwest."},
  5: {"title": "Recipe Share", "content": "Best 5-minute pasta you'll ever try."},
  6: {"title": "Productivity Hack", "content": "Try time-blocking your afternoon for deep work."},
  7: {"title": "Night Owl Thoughts", "content": "Why does inspiration only strike at 2:00 AM?"},
  8: {"title": "Book Club", "content": "Just finished 'Project Hail Mary'—absolutely incredible."},
  9: {"title": "Fitness Goal", "content": "Hit a new personal record on the bench press today!"},
  10: {"title": "Final Entry", "content": "Wrapping up the test series for the database migration."}
}

#path parameter
@app.get("/posts")
def get_all_posts(limit: int):
    if limit:
        return list(text_posts.values())[:limit]
    return text_posts

#query parameter
@app.get("/posts/{id}", response_model=PostResponse)
def get_posts_by_id(id: int):
    if id not in text_posts:
        raise HTTPException(status_code=404, detail="Post not found")
    return text_posts.get(id)


@app.post("/posts", response_model=PostResponse)
def create_post(post: PostCreate):
    new_post = {"title": post.title, "content": post.content}
    text_posts[max(text_posts.keys()) + 1] = new_post
    return new_post
