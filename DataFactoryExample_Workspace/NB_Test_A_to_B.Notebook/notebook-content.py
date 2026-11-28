# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "8b100483-0da3-4e9d-98b0-1a56054efdc2",
# META       "default_lakehouse_name": "DF_Lakehouse",
# META       "default_lakehouse_workspace_id": "a45b5a05-c0ba-4c9f-9c79-2d38cea66beb",
# META       "known_lakehouses": [
# META         {
# META           "id": "8b100483-0da3-4e9d-98b0-1a56054efdc2"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************


# Source Lakehouse A
SOURCE_WORKSPACE_ID = "a45b5a05-c0ba-4c9f-9c79-2d38cea66beb"
SOURCE_LAKEHOUSE_ID = "8b100483-0da3-4e9d-98b0-1a56054efdc2"

# Destination Lakehouse B
DEST_WORKSPACE_ID = "6fd8eeec-e918-4daf-813d-e62cae472f73"
DEST_LAKEHOUSE_ID = "362d2811-374b-4d6f-a982-42e6bc694728"

# Shortcut naming
SCHEMA_NAME = "dbo"
SCHEMA_SHORTCUT_NAME = "A_dbo"
FILES_SHORTCUT_NAME = "A_Files"


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************


import requests
import json
import time

BASE_URL = "https://api.fabric.microsoft.com/v1"

# Generate a fresh token
token = notebookutils.credentials.getToken("pbi")

headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

# Test authentication against Fabric REST API
test_url = (
    f"{BASE_URL}/workspaces/"
    f"{SOURCE_WORKSPACE_ID}"
)

response = requests.get(
    test_url,
    headers=headers
)

print("HTTP Status:", response.status_code)

if response.status_code == 200:
    print("SUCCESS: Fabric API authentication working.")
    print(response.json().get("displayName"))

elif response.status_code == 401:
    print("AUTHENTICATION FAILED: Token rejected.")
    print(response.text)

elif response.status_code == 403:
    print("AUTHENTICATION SUCCESSFUL, BUT ACCESS DENIED.")
    print(response.text)

else:
    print("API Response:")
    print(response.text)


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************


def get_all_shortcuts(workspace_id, lakehouse_id):

    url = (
        f"{BASE_URL}/workspaces/{workspace_id}"
        f"/items/{lakehouse_id}/shortcuts"
    )

    shortcuts = []

    while url:

        response = requests.get(
            url,
            headers=headers
        )

        response.raise_for_status()

        result = response.json()

        shortcuts.extend(result.get("value", []))

        # Handle pagination
        url = result.get("continuationUri")

    return shortcuts


# Get shortcuts from Destination Lakehouse B
existing_shortcuts = get_all_shortcuts(
    DEST_WORKSPACE_ID,
    DEST_LAKEHOUSE_ID
)

print("========== EXISTING SHORTCUTS ==========")

if existing_shortcuts:

    for shortcut in existing_shortcuts:

        print(
            "Path:", shortcut.get("path"),
            "| Name:", shortcut.get("name")
        )

else:

    print("No existing shortcuts found.")

print("\nTotal shortcuts:", len(existing_shortcuts))


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************


def create_schema_shortcut():

    # Check whether A_dbo already exists
    existing = any(
        s.get("path", "").strip("/") == "Tables"
        and s.get("name", "").lower()
        == SCHEMA_SHORTCUT_NAME.lower()
        for s in existing_shortcuts
    )

    if existing:
        print(
            "Schema shortcut already exists:",
            SCHEMA_SHORTCUT_NAME
        )
        return

    url = (
        f"{BASE_URL}/workspaces/{DEST_WORKSPACE_ID}"
        f"/items/{DEST_LAKEHOUSE_ID}/shortcuts"
    )

    payload = {
        "name": SCHEMA_SHORTCUT_NAME,
        "path": "Tables",
        "target": {
            "oneLake": {
                "workspaceId": SOURCE_WORKSPACE_ID,
                "itemId": SOURCE_LAKEHOUSE_ID,
                "path": f"Tables/{SCHEMA_NAME}"
            }
        }
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload
    )

    if response.status_code in (200, 201):

        print(
            "SUCCESS: Schema shortcut created:",
            SCHEMA_SHORTCUT_NAME
        )

    else:

        print("Schema shortcut creation failed.")
        print("Status:", response.status_code)
        print("Details:", response.text)

        response.raise_for_status()


create_schema_shortcut()


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************


def create_files_shortcut():

    # Check whether A_Files already exists
    existing = any(
        s.get("path", "").strip("/") == "Files"
        and s.get("name", "").lower()
        == FILES_SHORTCUT_NAME.lower()
        for s in existing_shortcuts
    )

    if existing:
        print(
            "Files shortcut already exists:",
            FILES_SHORTCUT_NAME
        )
        return

    url = (
        f"{BASE_URL}/workspaces/{DEST_WORKSPACE_ID}"
        f"/items/{DEST_LAKEHOUSE_ID}/shortcuts"
    )

    payload = {
        "name": FILES_SHORTCUT_NAME,
        "path": "Files",
        "target": {
            "oneLake": {
                "workspaceId": SOURCE_WORKSPACE_ID,
                "itemId": SOURCE_LAKEHOUSE_ID,
                "path": "Files"
            }
        }
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload
    )

    if response.status_code in (200, 201):

        print(
            "SUCCESS: Files shortcut created:",
            FILES_SHORTCUT_NAME
        )

    else:

        print("Files shortcut creation failed.")
        print("Status:", response.status_code)
        print("Details:", response.text)

        response.raise_for_status()


create_files_shortcut()


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************


# Fetch latest shortcuts from Destination Lakehouse B
final_shortcuts = get_all_shortcuts(
    DEST_WORKSPACE_ID,
    DEST_LAKEHOUSE_ID
)

print("========== FINAL VERIFICATION ==========")

expected_shortcuts = {
    "A_dbo": {
        "path": "Tables",
        "source_path": "Tables/dbo"
    },
    "A_Files": {
        "path": "Files",
        "source_path": "Files"
    }
}

found_shortcuts = {}

for s in final_shortcuts:

    name = s.get("name")

    if name in expected_shortcuts:

        found_shortcuts[name] = s

        target = s.get("target", {}).get("oneLake", {})

        print("\nShortcut:", name)
        print("Destination Path:", s.get("path"))
        print("Source Workspace:", target.get("workspaceId"))
        print("Source Lakehouse:", target.get("itemId"))
        print("Source Path:", target.get("path"))

        expected = expected_shortcuts[name]

        correct = (
            s.get("path", "").strip("/") == expected["path"]
            and target.get("workspaceId") == SOURCE_WORKSPACE_ID
            and target.get("itemId") == SOURCE_LAKEHOUSE_ID
            and target.get("path") == expected["source_path"]
        )

        print("Verification:", "PASSED" if correct else "FAILED")

        if not correct:
            print("WARNING: Shortcut configuration does not match.")

print("\n========== SUMMARY ==========")

for name in expected_shortcuts:

    if name in found_shortcuts:
        print(name, "- FOUND")
    else:
        print(name, "- MISSING")

if all(name in found_shortcuts for name in expected_shortcuts):
    print("\nBoth shortcuts found. Check individual verification results above.")
else:
    print("\nWARNING: One or more shortcuts are missing.")


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
