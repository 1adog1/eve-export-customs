import time
import sqlite3

from contextlib import closing

from SDE import SDE_Base

class Handler(SDE_Base.Base):

    sdeURL = "https://sde.evetech.net/tranquility/"
    approvedExtensions = [".fb", ".fbs", ".bfbs", ".schema.json", ".jsonl"]

    def __init__(
        self, 
        versionVariables, 
        cacheDatabaseName = "/ridley/memory_cache",
        cacheResponses = True
    ):

        self.cacheDatabaseName = cacheDatabaseName

        self.cacheResponses = cacheResponses

        self.specExpiration = int(time.time() + ((86400 + 43200 - (time.time() % 86400)) % 86400))
        self.secondaryExpiration = int(time.time() + (86400 * 7))

        self.verifyCache()
        self.buildUserAgent(versionVariables)

        self.tables = []
        self.specRelease = None
        self.buildSpec()

    def verifyCache(self):

        with closing(
            sqlite3.connect(
                "file:{database_name}?mode=memory&cache=shared".format(database_name=self.cacheDatabaseName),
                uri=True
            )
        ) as connection:

            checkQuery = connection.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='sdecache'")

            if checkQuery.fetchone() is None:
                raise Exception("The SDE Cache has not been initialized. Use SDE.CacheHandler() to initialize the cache.")

    def buildUserAgent(self, versionVariables):

        self.userAgent = "{app_name}/{app_version} ({contact_info}; +{app_github})".format(
            app_name = versionVariables.app_name,
            app_version = versionVariables.app_version,
            contact_info = versionVariables.client_contact_info,
            app_github = versionVariables.app_github
        )

    def buildSpec(self):

        specRequest = self.makeRequest(
            path = "/",
            release = "latest",
            expiration = self.specExpiration,
            retries = 1
        )

        if specRequest["Success"]:

            self.specRelease = specRequest["Data"]["release"]
            self.tables = [x for x in specRequest["Data"]["tables"]]


    def call(self, table: str, extension: (str | None) = None, record: (str | None) = None, retries: int = 0):
        """Makes an SDE Request

        Args:
            table: The name of the SDE table
            extension: 
                .fb:            The full flatbuffers binary export of the table <br>
                .fbs:           The IDL flatbuffers schema for the table <br>
                .bfbs:          The binary flatbuffers schema for the table <br>
                .schema.json:   The JSON schema for the table <br>
                .jsonl:         The full jsonl export of the table <br>
            record: The key of the record to query. extension is ignored when this value is specified; all records are returned in JSON format.
            retries: The integer number of retries to attempt in the event of an error.
        Returns:
            A Dictionary: {"Success": bool, "Data Type": str, "Data": (dict | list | str | None), "Status Code": int, "Headers": dict}
        """

        if table in self.tables:

            if (record is not None) or (extension in self.approvedExtensions):

                path = "/" + table + (("/" + str(record) + ".json") if record is not None else extension)

                return self.makeRequest(
                    path = path,
                    release = self.specRelease,
                    expiration = self.secondaryExpiration,
                    retries = retries
                )

            else:

                raise NameError("The requested extension '" + extension + "' is not valid.")

        else:

            raise NameError("The requested table '" + table + "' is not registered.")
