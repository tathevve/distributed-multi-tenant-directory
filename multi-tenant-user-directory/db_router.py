import hashlib
import psycopg2
from config import DB_PRIMARY, DB_REPLICA, DB_SHARDS

class DatabaseRouter:
    @staticmethod
    def get_shard_index(tenant_id):
        """Deterministic hashing for Sharding."""
        hash_digest = hashlib.md5(tenant_id.encode()).hexdigest()
        return int(hash_digest, 16) % len(DB_SHARDS)

    @staticmethod
    def get_write_connection(tenant_id):
        """Route Write to the correct Primary Shard."""
        idx = DatabaseRouter.get_shard_index(tenant_id)
        return psycopg2.connect(**DB_SHARDS[idx])

    @staticmethod
    def get_read_connection():
        """Route Read to the Replica database."""
        return psycopg2.connect(**DB_REPLICA)