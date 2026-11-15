import os #library for retrieving environmental variables
import requests


#checking env variables in Bash command: env
#checking env variables in Powershell command: dir Env:

API_KEY  = os.environ.get("GOOGLE_SHEET_LLM_API")
APP_ID  = os.environ.get("APP_ID_GOOGLE_SHEET_LLM")
#Use these credentials in your API requests by including them as headers:

headers = {
    "x-app-id": APP_ID,
    "x-app-key": API_KEY 
}
