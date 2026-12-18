from fastapi import FastAPI
app = FastAPI()

@app.get('/') #/ is the url ,path parameter tells give me the below code ,get is to retrieve the data
def get_students(): # ':' tells we have intialiase
  return{"students":["ram","shyan","krishna"]}

@app.post("/students")
def post_students():
  return{"message":"students added successfully"}

@app.put("/students")
def put_students():
  return{"message":"students inforrmation is updated"}

@app.delete("/students")
def delete_students():
  return{"message ":"student information is deleted succesfully"}