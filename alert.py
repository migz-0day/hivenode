#!/usr/bin/env python3

import os 
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()
WEBHOOK=os.getenv("DISCORD_HOOK")

def alert(ip,location,username,password):
    if not WEBHOOK:
        print("[!]No webhook in .env")
        return

    payload={
        "embeds":[
         { "title":"Hivenode attack detected",
           "color":3066993,
           "fields":[
             {"name":"iP","value":ip,"inline":True},
             {"name":"location","value":location,"inline":True},
             {"name":"username","value":username,"inline":True},
             {"name":"password","value":password,"inline":True} 
        ],
        "footer":{"text":"Hivenode simulated attack"},
        "timestamp":datetime.now().astimezone().isoformat()
       }
      ]
     }
        
    try:
        requests.post(WEBHOOK,json=payload,timeout=5)
        print(f"[+]Discord alert sent for{ip}")
    except Exception as err:
        print(f"[!] discord failed {err}")

