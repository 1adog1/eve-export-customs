import sqlite3

class CacheHandler:

    def __init__(self, cacheDatabaseName = "/ridley/memory_cache"):

        self.databaseConnection = sqlite3.connect(
            "file:{database_name}?mode=memory&cache=shared".format(database_name=cacheDatabaseName),
            uri=True
        )

        self.databaseConnection.execute("""
            CREATE TABLE IF NOT EXISTS sdecache (
                path TEXT NOT NULL,
                sde_release TEXT NOT NULL,
                expiration INTEGER NOT NULL,
                response TEXT NOT NULL,
                PRIMARY KEY (path, sde_release)
            )
        """)

    def close(self):
        self.databaseConnection.close()
