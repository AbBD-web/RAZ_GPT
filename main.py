from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from ai_model import generate_reply
import sqlite3

app = FastAPI(title="RAZ GPT API")
user_memory = {}
DATABASE = "database.db"

class ChatMessage(BaseModel):
    telegram_id: str
    username: str
    message: str
    language: Optional[str] = "auto"
    dialect: Optional[str] = "egyptian_arabic"

def get_user_id(telegram_id, username):
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute("SELECT id FROM users WHERE telegram_id=?", (telegram_id,))
    res = c.fetchone()
    if res:
        user_id = res[0]
    else:
        c.execute("INSERT INTO users (username, telegram_id) VALUES (?, ?)", (username, telegram_id))
        conn.commit()
        user_id = c.lastrowid
    conn.close()
    return user_id

@app.post("/chat")
def chat(msg: ChatMessage):
    user_id = get_user_id(msg.telegram_id, msg.username)
    if user_id not in user_memory:
        user_memory[user_id] = []
    user_memory[user_id].append(msg.message)
    memory_context = "\n".join(user_memory[user_id][-5:])
    prompt = f"رد على الرسائل السابقة باللهجة {msg.dialect} وكأنك صديق ذكي:\n{memory_context}\nالرسالة الجديدة: {msg.message}\nرد:"
    reply = generate_reply(prompt)
    return {"response": reply}