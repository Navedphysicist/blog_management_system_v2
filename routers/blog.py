from fastapi import APIRouter, Depends
from schemas import BlogDisplay,BlogCreate
from db.database import get_db
from sqlalchemy.orm import Session
from db.models import Blog


router = APIRouter(
    prefix="/blog",
    tags=["Blogs"]
)

@router.post('/',response_model=BlogDisplay)
def create_blog(blog:BlogCreate,db:Session = Depends(get_db)):
    new_blog = Blog(title =blog.title, content= blog.content)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog
