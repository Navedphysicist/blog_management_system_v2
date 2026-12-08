from pydantic import BaseModel


# Schema for incoming data (Request Body)
class BlogCreate(BaseModel):
    title:str
    content:str
    
    
# Schema for outgoing data (Response)
class BlogDisplay(BaseModel):
    id:int
    title:str
    content:str
    
    class Config:
        from_attributes = True
        

        
    