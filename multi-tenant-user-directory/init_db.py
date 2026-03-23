import psycopg2
from config import DB_SHARDS, DB_REPLICA

def setup():
    table_sql = """
    CREATE TABLE IF NOT EXISTS users (
        user_id UUID PRIMARY KEY,
        tenant_id VARCHAR(50) NOT NULL,
        email VARCHAR(255) NOT NULL,
        full_name VARCHAR(200) NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    CREATE INDEX IF NOT EXISTS idx_tenant ON users(tenant_id);
    """
    
    for config in DB_SHARDS:
        conn = psycopg2.connect(**config)
        conn.cursor().execute(table_sql)
        conn.commit()
        conn.close()

    conn = psycopg2.connect(**DB_REPLICA)
    conn.cursor().execute(table_sql)
    conn.commit()
    conn.close()
    
    print("All databases (Shards & Replica) initialized with clean schema.")

if __name__ == "__main__":
    setup()