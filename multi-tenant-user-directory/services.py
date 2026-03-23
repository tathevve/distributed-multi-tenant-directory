import uuid
import json
from config import REDIS_CLIENT
from db_router import DatabaseRouter

class UserService:
    @staticmethod
    def create_user(tenant_id, email, name):
        """ACID Write operation to Shard."""
        conn = DatabaseRouter.get_write_connection(tenant_id)
        cur = conn.cursor()
        u_id = str(uuid.uuid4())
        try:
            cur.execute(
                "INSERT INTO users (user_id, tenant_id, email, full_name) VALUES (%s, %s, %s, %s)",
                (u_id, tenant_id, email, name)
            )
            conn.commit()
            # Clear cache to ensure consistency
            REDIS_CLIENT.delete(f"user:{u_id}")
            return u_id
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            cur.close()
            conn.close()

    @staticmethod
    def get_user(tenant_id, user_id):
        """Read operation using NoSQL Cache + Replica."""
        cached = REDIS_CLIENT.get(f"user:{user_id}")
        if cached:
            return json.loads(cached), "REDIS_CACHE"

        conn = DatabaseRouter.get_read_connection()
        cur = conn.cursor()
        try:
            cur.execute("SELECT user_id, email, full_name FROM users WHERE user_id = %s", (user_id,))
            user = cur.fetchone()
            if user:
                data = {"id": user[0], "email": user[1], "name": user[2]}
                REDIS_CLIENT.setex(f"user:{user_id}", 300, json.dumps(data))
                return data, "REPLICA_DB"
            return None, "NOT_FOUND"
        finally:
            cur.close()
            conn.close()