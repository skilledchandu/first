from config import HF_API_KEY
import requests
from PIL import Image
import io
import os
from colorama import init 
import json


def query_hf_api(api_url,payload=None,files=None,method="post")
    headers = {"Authorization": f"Bearer {HF_API_KEY}"}


    try:
         if method.lower() = "post":
         
         response = requests.post(api_url,headers=headers,json=payload,files=files)
         
         else:
              response = request.get(api_url, headers=headers,params=payload)
        
         if response.status_code != 200:
              raise Exception(f"Status{response.status_code}:{response.text}")
         

         return response.content
    except Exception as e:
         




   
