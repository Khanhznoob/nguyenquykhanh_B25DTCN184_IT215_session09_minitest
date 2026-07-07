from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()

tickets_db = [
    {"id": 1, "movie_name": "Doctor Strange 3", "room_code": "IMAX-01", "quantity": 2, "status": "confirmed", "created_at": "2026-07-01T19:00:00Z"},
    {"id": 2, "movie_name": "Avatar 3", "room_code": "PREMIUM-02", "quantity": 1, "status": "confirmed", "created_at": "2026-07-01T20:15:00Z"}
]

class Tickets(BaseModel):
    id: int
    movie_name: str
    room_code: str
    quantity: int
    status: str
    created_at: datetime

# Ham lay danh sach ve
@app.get('/tickets', status_code = status.HTTP_200_OK)
def get_ticket():
    return {
        'data': tickets_db,
        'message': 'Danh sach ve.'
    }

@app.post('/tickets/{ticket_id}', status_code = status.HTTP_201_CREATED)
def add_ticket(ticket_id: int, ticket: Tickets):
    flag = True
    for i in tickets_db:
        if i['id'] == ticket_id:
            flag = False
            raise HTTPException (
                status_code = status.HTTP_400_BAD_REQUEST,
                detail = 'Trung lap id'
            )
    new_ticket = {
        'id': len(tickets_db) + 1,
        'movie_name': ticket.movie_name,
        'room_code': ticket.room_code,
        'quantity': ticket.quantity,
        'status': 'comfirmed',
        'create_at': datetime.now()
    }
    if not ticket.movie_name:
        flag = False
        raise HTTPException (
            status_code = status.HTTP_400_BAD_REQUEST,
            detail = 'Khong duoc de trong ten phim.'
        )
    if not ticket.room_code:
        flag = False
        raise HTTPException (
            status_code = status.HTTP_400_BAD_REQUEST,
            detail = 'Khong duoc de trong ma phong.',
        )
    valid_quantity = [1,2,3,4,5,6,7,8,9,10]
    if ticket.quantity not in valid_quantity:
        flag = False
        raise HTTPException (
            status_code = status.HTTP_400_BAD_REQUEST,
            detail = 'Gia tri khong hop le.'
        )
    for i in tickets_db:
        if i['movie_name'] == ticket.movie_name and i['room_code'] == ticket.room_code:
            flag = False
            raise HTTPException (
                status_code = status.HTTP_400_BAD_REQUEST,
                detail = 'Gia tri khong hop le.'
            )
    if flag != False:
        tickets_db.append(new_ticket)
        return tickets_db
    else:
        raise HTTPException (
            status_code = status.HTTP_400_BAD_REQUEST
        )

# @app.delete('/tickets/{ticket_id}')
# def delete__ticket(ticket_id: int):
    from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()

tickets_db = [
    {"id": 1, "movie_name": "Doctor Strange 3", "room_code": "IMAX-01", "quantity": 2, "status": "confirmed", "created_at": "2026-07-01T19:00:00Z"},
    {"id": 2, "movie_name": "Avatar 3", "room_code": "PREMIUM-02", "quantity": 1, "status": "confirmed", "created_at": "2026-07-01T20:15:00Z"}
]

class Tickets(BaseModel):
    id: int
    movie_name: str
    room_code: str
    quantity: int
    status: str
    created_at: datetime

# Ham lay danh sach ve
@app.get('/tickets', status_code = status.HTTP_200_OK)
def get_ticket():
    return {
        'data': tickets_db,
        'message': 'Danh sach ve.'
    }

@app.post('/tickets/{ticket_id}', status_code = status.HTTP_201_CREATED)
def add_ticket(ticket_id: int, ticket: Tickets):
    flag = True
    for i in tickets_db:
        if i['id'] == ticket_id:
            flag = False
            raise HTTPException (
                status_code = status.HTTP_400_BAD_REQUEST,
                detail = 'Trung lap id'
            )
    new_ticket = {
        'id': len(tickets_db) + 1,
        'movie_name': ticket.movie_name,
        'room_code': ticket.room_code,
        'quantity': ticket.quantity,
        'status': 'comfirmed',
        'create_at': datetime.now()
    }
    if not ticket.movie_name:
        flag = False
        raise HTTPException (
            status_code = status.HTTP_400_BAD_REQUEST,
            detail = 'Khong duoc de trong ten phim.'
        )
    if not ticket.room_code:
        flag = False
        raise HTTPException (
            status_code = status.HTTP_400_BAD_REQUEST,
            detail = 'Khong duoc de trong ma phong.',
        )
    valid_quantity = [1,2,3,4,5,6,7,8,9,10]
    if ticket.quantity not in valid_quantity:
        flag = False
        raise HTTPException (
            status_code = status.HTTP_400_BAD_REQUEST,
            detail = 'Gia tri khong hop le.'
        )
    for i in tickets_db:
        if i['movie_name'] == ticket.movie_name and i['room_code'] == ticket.room_code:
            flag = False
            raise HTTPException (
                status_code = status.HTTP_400_BAD_REQUEST,
                detail = 'Gia tri khong hop le.'
            )
    if flag != False:
        tickets_db.append(new_ticket)
        return tickets_db
    else:
        raise HTTPException (
            status_code = status.HTTP_400_BAD_REQUEST
        )