import socketio

sio = socketio.Client()

SERVER = "http://127.0.0.1:5000"

@sio.event
def connect():
    print("Connected!")

@sio.event
def message(data):
    print(data)

sio.connect(SERVER)

while True:
    msg = input("You: ")
    sio.send(msg)