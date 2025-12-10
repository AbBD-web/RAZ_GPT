import sqlite3
import json

conn = sqlite3.connect('database.db')
c = conn.cursor()

c.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    telegram_id TEXT UNIQUE,
    rank TEXT DEFAULT 'Free',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
''')

c.execute('''
CREATE TABLE IF NOT EXISTS ranks (
    rank_name TEXT PRIMARY KEY,
    features TEXT
)
''')

c.execute('''
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    content TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(id)
)
''')

ranks = {
    "Free": ["basic_chat"],
    "Silver": ["basic_chat", "code_suggestions", "design_suggestions"],
    "Gold": ["all_features", "video_generation", "advanced_projects"],
    "Diamond": ["all_features", "priority_support", "full_memory"],
    "Owner": ["all_features", "full_control"]
}

for rank, features in ranks.items():
    c.execute("INSERT OR IGNORE INTO ranks (rank_name, features) VALUES (?, ?)", (rank, json.dumps(features)))

conn.commit()
conn.close()
print("Database initialized successfully!")