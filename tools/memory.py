import sqlite3

# connect DB (creates file automatically)
conn = sqlite3.connect("memory.db", check_same_thread=False)
cursor = conn.cursor()

# create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS memory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT
)
""")
conn.commit()


# 🔹 SAVE MEMORY
def save_memory_tool(text):
    cursor.execute("INSERT INTO memory (content) VALUES (?)", (text,))
    conn.commit()
    return f"Saved: {text}"


# 🔹 GET MEMORY
def get_memory_tool():
    cursor.execute("SELECT content FROM memory ORDER BY id DESC LIMIT 5")
    rows = cursor.fetchall()

    if not rows:
        return "No memory found."

    memories = [row[0] for row in rows]
    return "\n".join(memories)
