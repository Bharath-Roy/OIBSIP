from __future__ import annotations

from datetime import datetime

from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit, join_room, leave_room


app = Flask(__name__)
app.config["SECRET_KEY"] = "oibsip-chat-secret"
socketio = SocketIO(app, cors_allowed_origins="*", async_mode="threading")

ROOM = "main"
active_users: dict[str, str] = {}


def current_time() -> str:
    return datetime.now().strftime("%I:%M %p")


def broadcast_user_count() -> None:
    socketio.emit("user_count", {"count": len(active_users)}, to=ROOM)


@app.route("/")
def index():
    return render_template("index.html")


@socketio.on("join")
def handle_join(data):
    username = str(data.get("username", "")).strip()[:24]
    if not username:
        emit("join_error", {"message": "Username is required."})
        return

    active_users[request.sid] = username
    join_room(ROOM)
    emit("joined", {"username": username, "time": current_time()})
    emit(
        "system_message",
        {"message": f"{username} joined the chat.", "time": current_time()},
        to=ROOM,
        include_self=False,
    )
    broadcast_user_count()


@socketio.on("chat_message")
def handle_chat_message(data):
    username = active_users.get(request.sid)
    message = str(data.get("message", "")).strip()
    if not username or not message:
        return

    emit(
        "chat_message",
        {
            "username": username,
            "message": message[:500],
            "time": current_time(),
        },
        to=ROOM,
    )


@socketio.on("typing")
def handle_typing(data):
    username = active_users.get(request.sid)
    if not username:
        return

    emit(
        "typing",
        {
            "username": username,
            "isTyping": bool(data.get("isTyping")),
        },
        to=ROOM,
        include_self=False,
    )


@socketio.on("disconnect")
def handle_disconnect():
    username = active_users.pop(request.sid, None)
    if username:
        leave_room(ROOM)
        emit(
            "system_message",
            {"message": f"{username} left the chat.", "time": current_time()},
            to=ROOM,
        )
        broadcast_user_count()


if __name__ == "__main__":
    socketio.run(app, host="127.0.0.1", port=5000, debug=True, allow_unsafe_werkzeug=True)
