import os
import time

def analyze_metadata(file_path):
    stats = os.stat(file_path)

    created = stats.st_ctime
    modified = stats.st_mtime

    flags = []
    risk = 0.0

    if modified > created:
        flags.append("File modified after creation")
        risk += 0.4

    return {
        "module": "metadata",
        "risk_score": min(risk, 1.0),
        "flags": flags,
        "details": {
            "created_time": time.ctime(created),
            "modified_time": time.ctime(modified)
        }
    }
