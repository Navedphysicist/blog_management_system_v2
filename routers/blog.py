from fastapi import APIRouter, Depends, HTTPException
from schemas import BlogDisplay,BlogCreate
from db.database import get_db
from sqlalchemy.orm import Session
from db.models import Blog
from typing import List, Optional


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

@router.get('/',response_model=List[BlogDisplay])
def get_all_blogs(db:Session = Depends(get_db)):
    blogs = db.query(Blog).all()
    return blogs
    
@router.get('/{id}',response_model=BlogDisplay)
def get_blog(id:int,db:Session = Depends(get_db)):
    blog = db.query(Blog).filter(Blog.id == id).first()
    return blog

@router.put("/{id}",response_model=BlogDisplay)
def update_blog(id:int,blog:BlogCreate,db:Session = Depends(get_db)):
    existing_blog = db.query(Blog).filter(Blog.id == id).first()
    
    if not existing_blog:
        raise HTTPException(status_code=404,detail="Blog not found")
        
    
    existing_blog.title = blog.title
    existing_blog.content = blog.content
    db.commit()
    db.refresh(existing_blog)
    return existing_blog
    
    
@router.delete("/{id}")
def delete_blog(id:int,db:Session = Depends(get_db)):
    blog_to_delete = db.query(Blog).filter(Blog.id == id).first()
    
    if not blog_to_delete:
        raise HTTPException(status_code=404,detail="Blog not found")
    
    db.delete(blog_to_delete)
    db.commit()
    return {"message": "Deleted successfully"}