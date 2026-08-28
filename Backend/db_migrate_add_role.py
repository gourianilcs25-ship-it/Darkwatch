import sqlite3
import os

DB = os.path.join(os.path.dirname(__file__), 'darkwatch.db')
print('DB path:', DB)
conn = sqlite3.connect(DB)
cur = conn.cursor()
# check if role column exists
cur.execute("PRAGMA table_info('user')")
cols = [r[1] for r in cur.fetchall()]
print('columns:', cols)
if 'role' not in cols:
    print('Adding role column')
    cur.execute("ALTER TABLE user ADD COLUMN role VARCHAR(32) DEFAULT 'analyst'")
    conn.commit()
    print('role column added')
else:
    print('role column already present')
conn.close()
