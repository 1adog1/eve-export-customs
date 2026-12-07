import sqlite3

class CacheHandler:

    def __init__(self, cacheDatabaseName = "/ridley/memory_cache"):

        self.databaseConnection = sqlite3.connect(
            "file:{database_name}?mode=memory&cache=shared".format(database_name=cacheDatabaseName),
            uri=True
        )

        self.databaseConnection.execute("""
            CREATE TABLE IF NOT EXISTS esicache (
                endpoint TEXT NOT NULL,
                hash TEXT NOT NULL,
                expiration INTEGER NOT NULL,
                response TEXT NOT NULL,
                PRIMARY KEY (endpoint, hash)
            )
        """)

    def close(self):
        self.databaseConnection.close()
