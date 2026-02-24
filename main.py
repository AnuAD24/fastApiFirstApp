from fastapi import FastAPI,Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app=FastAPI()

templates=Jinja2Templates(directory="templates")

posts: list[dict]=[
    {"title":"fastApi",
    "content":"This is the first simple fast api app"},
    {
    "title":"fastApi2",
    "content":"Hello World...!!"
    }
]
@app.get("/",include_in_schema=False)
@app.get("/abc",include_in_schema=False)
def home(request: Request):
    return templates.TemplateResponse(request,"home.html",{"posts":posts, "title":"Home Page"})

@app.get("/posts")
def post():
    return posts