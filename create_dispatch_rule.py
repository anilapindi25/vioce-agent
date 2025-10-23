"""
Script to create a SIP dispatch rule in LiveKit using the API.
Run this script to register the telephony_agent dispatch rule.
"""

import os
from dotenv import load_dotenv
import requests
from livekit import api

load_dotenv()

# Get LiveKit credentials from environment
LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY")
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET")
LIVEKIT_URL = os.getenv("LIVEKIT_URL", "wss://voice-agent-dg3vuwno.livekit.cloud")

if not LIVEKIT_API_KEY or not LIVEKIT_API_SECRET:
    print("ERROR: LIVEKIT_API_KEY and LIVEKIT_API_SECRET must be set in .env file")
    exit(1)

# Extract the API endpoint from the WebSocket URL
# Convert wss://your-project.livekit.cloud to https://your-project.livekit.cloud
api_url = LIVEKIT_URL.replace("wss://", "https://").replace("ws://", "http://")

# Create the dispatch rule
dispatch_rule = {
    "name": "telephony-individual",
    "rule": {
        "dispatchRuleIndividual": {
            "roomPrefix": "call-"
        }
    },
    "roomConfig": {
        "agents": [
            {
                "agentName": "telephony_agent",
                "metadata": "inbound call"
            }
        ]
    }
}

# Generate JWT token for authorization
token = api.AccessToken(LIVEKIT_API_KEY, LIVEKIT_API_SECRET)
# Add video grant with admin permissions
token.with_grants(api.VideoGrants(
    room_admin=True,
    room_create=True,
))
jwt_token = token.to_jwt()

headers = {
    "Authorization": f"Bearer {jwt_token}",
    "Content-Type": "application/json"
}

# Make the API request
endpoint = f"{api_url}/sip/dispatch_rule"

print(f"Creating dispatch rule at: {endpoint}")
print(f"Rule name: {dispatch_rule['name']}")
print(f"Agent name: telephony_agent")

try:
    response = requests.post(endpoint, json=dispatch_rule, headers=headers)
    
    if response.status_code in [200, 201]:
        print("\n✅ SUCCESS! Dispatch rule created successfully.")
        print(f"Response: {response.json()}")
    else:
        print(f"\n❌ ERROR: Failed to create dispatch rule")
        print(f"Status code: {response.status_code}")
        print(f"Response: {response.text}")
        
except Exception as e:
    print(f"\n❌ ERROR: {e}")
    print("\nTroubleshooting:")
    print("1. Check that LIVEKIT_URL is correct in your .env file")
    print("2. Verify LIVEKIT_API_KEY and LIVEKIT_API_SECRET are valid")
    print("3. Ensure your LiveKit project has SIP features enabled")
