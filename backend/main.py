from fastapi import FastAPI

app = FastAPI(title="Blog", version="0.1.0")

@app.get("/") #to retrieve data from the server, we use GET method
def hello():
    return {"message": "Hello World"}

@app.post("/") #to send data to the server, we use POST method
def create_blog():
    return {"message": "Blog created"}

@app.put("/") #to update data on the server, we use PUT method
def update_blog():
    return {"message": "Blog updated"}

@app.patch("/") #to update data on the server, we use PATCH method
def patch_blog():
    return {"message": "Blog patched"}
#what is the difference between PUT and PATCH method?
#PUT is used to update the entire resource, while PATCH is used to update only specific fields 
# of the resource.
