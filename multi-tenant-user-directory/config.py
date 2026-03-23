import redis

# Core Databases
DB_PRIMARY = {'host': 'localhost', 'port': 5432, 'database': 'user_directory_primary', 'user': 'postgres', 'password': 'postgres'}
DB_REPLICA = {'host': 'localhost', 'port': 5432, 'database': 'user_directory_replica', 'user': 'postgres', 'password': 'postgres'}

# Shards
DB_SHARDS = [
    {'host': 'localhost', 'port': 5432, 'database': 'user_directory_shard_0', 'user': 'postgres', 'password': 'postgres'},
    {'host': 'localhost', 'port': 5432, 'database': 'user_directory_shard_1', 'user': 'postgres', 'password': 'postgres'},
    {'host': 'localhost', 'port': 5432, 'database': 'user_directory_shard_2', 'user': 'postgres', 'password': 'postgres'}
]

# NoSQL Cache (Redis)
REDIS_CLIENT = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)