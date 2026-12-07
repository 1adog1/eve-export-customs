import json

from datetime import datetime, timezone

from ExportCustomsConfig import Config
import SDE

language = "en"

types = {}

configVariables = Config()

def getTimeMark():

    currentTime = datetime.now(timezone.utc)
    return currentTime.strftime("%d %B, %Y - %H:%M:%S EVE")

print("[{Time}] Starting Update...\n".format(Time=getTimeMark()))

SDECache = SDE.CacheHandler()

SDEHandler = SDE.Handler(
    configVariables.versioning,
    cacheResponses = False
)

print("[{Time}] Getting Type names...\n".format(Time=getTimeMark()))

typesCall = SDEHandler.call(table="types", extension=".jsonl", retries=1)

if typesCall["Success"]:

    for eachType in typesCall["Data"]:

        types[eachType["typeID"]] = eachType["name"][language]

else:
        
    raise Exception("Failed to get list of types.")

# Memory cleanup
del typesCall

SDECache.close()

print("[{Time}] - Exporting Data...\n".format(Time=getTimeMark()))

with open("static/TypeIDs.json", "w") as outputFile:
    json.dump(types, outputFile, indent=1)

print("\n[{Time}] Concluded!".format(Time=getTimeMark()))