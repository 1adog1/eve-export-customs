import argparse

from ExportCustomsConfig import Config
import app

configVariables = Config()

processor = app.App(
    configVariables.app.target_alliances, 
    configVariables.app.target_corps, 
    configVariables.app.target_exclusions, 
    configVariables.app.target_regions, 
    configVariables.neucore_auth,
    configVariables.versioning
)
processor.generate_report(
    configVariables.app.report_title, 
    configVariables.app.target_types, 
    configVariables.app.webhook_platform, 
    configVariables.app.webhook_url
)
