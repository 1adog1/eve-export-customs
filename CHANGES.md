# Major Version Trainee - 0 - 0 Update

## Config
- Brought in a config data management module to distribute that data to the app.
- Added versioning and a changelog.
- New required config variable: `[App][ClientContactInfo]` / `ENV_CONTRACT_MONITORING_EVE_CLIENT_CONTACT_INFO`.

## ESI
- ESI calls now transmit a User-Agent. 
- Added in-memory ESI and SDE caches.
- The OpenAPI Spec is now used to define available endpoints.
- Created a new SDE Handler.

## Static Data
- Rewrote `updateTypeIDs.py` to use the SDE.
- The `geographicInformationV#.json` file has been redesigned using SDE data.
- Created `stationInformationV#.json`.
- Added `staticMapper.py` to update `geographicInformationV#.json` and `stationInformationV#.json`.
