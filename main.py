from fastapi import FastAPI

app = FastAPI()
books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]

@app.get('/Student')
def get_student():
    data=[]
    for i in range(0,len(books)):
        if books[i]['quantity'] <=5:
            data.append(books[i])
   
    
    if len(data)==0:
        return{
            'message':'Không thành công',
            'data':[]
        }
    else:
        return{
            
                'message':'Lấy thành công',
                'data': data
            }