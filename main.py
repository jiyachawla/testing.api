from fastapi import FastAPI
app = FastAPI()
students=[]

@app.get("/test")
def test():
    return {"message":"Student API is working"}
@app.get("/students")
def get_students():
    return students

@app.post("/students")
def add_student(name:str):
    students.append(name)
    return {"message":"Student Added Successfully"}

@app.put("/students/{id}")
def update_student(id:int,name:str):
    students[id]=name
    return {"message":"Student Updated Successfully"}

@app.patch("/students/{id}")
def patch_student(id:int,name:str):
    students[id]=name
    return {"message":"Student Partially Updated"}

@app.delete("/students/{id}")
def delete_student(id:int):
    students.pop(id)
    return {"message":"Student Deleted Successfully"}