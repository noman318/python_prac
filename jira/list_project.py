import requests
from requests.auth import HTTPBasicAuth
import json
import os
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()
jira_api_token = os.getenv("API_TOKEN")
jira_api_usrmail = os.getenv("USER_EMAIL")
jira_url = os.getenv("JIRA_URL")

auth = HTTPBasicAuth(jira_api_usrmail, jira_api_token)

headers = {
  "Accept": "application/json"
}

response = requests.request(
   "GET",
   f"{jira_url}/rest/api/3/project/recent",
   headers=headers,
   auth=auth
)


print(json.dumps(json.loads(response.text), sort_keys=True, indent=4, separators=(",", ": ")))