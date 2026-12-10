## Hivenode
Medium-interaction SSH honeypot built with paramiko.It captures brute-force attacks ,logs with GeoIp,alerts via discord and a dashboard.

>[!NOTE]          
It used to be low-interaction now its medium due to the shell module added.In lapot.py you can change THRESHHOLD at line 27 
```python
THRESHOLD = 56
```
meaning at 56  attempts a fake shell is open on the attacker side.But there is an issue at 56 when performing a brute force attack the shell will fail to open,so change the THRESHOLD to 2 and try to login `ssh test@127.0.0.1 -p 2222 ` enter first and second password and the shell will open.Its a fake shell but commands like cd,ls,cat,head can work so you can try to find the permission.txt file and open it.The shell also has some minor issues. 


# Tools used
* python 
* Typescript 
* Html/css
* Discord Webhooks .join  [Discord Hivenode server](https://discord.gg/ucAQrZgMd)
* ip-api.com -for GeoIp API. 
* paramiko -ssh server simulation(Transport,serverimterface,RSAkey) i used illustrations that are on ![server.py](https://github.com/paramiko/paramiko/blob/main/paramiko/server.py) by paramiko.

# ServerInterface.
 We subclass paramiko.ServerInterface:
* get_allowed_auths() -returns password only,forces attacker to send password    
* check_auth_password(username,password) -logs ip,location,username,password to logs/attacks.json 
* check_channel_request() -accepts session to keep attacker active

# Logging
once there is an attack we get logs/attacks.json where all attacks will be stored
```json:attacks.json
{"time": "2026-10-21 11:33:24", "ip": "127....", "location": "local /kali", "username": "root", "password": "password123"}
``` 

<img width="1565" height="866" alt="attackjson" src="https://github.com/user-attachments/assets/c033adad-552c-460f-b141-6cc9f2ece9f2" />

# GeoIP
get_loc(ip) in lapot.py -if ip starts with 127.,192.168.,10. - returns local/kali,else it calls `http://ip-api.com/json/{ip}` 

# Discord Module
alerts.py is a separated module imported by lapot.py loads DISCORD_HOOK from .env .alert() builds a discord embed which i had to make it a list rather than a dictionary and use payload as the dictionary containing the embeds because it kept on failing on the original
```python:alert.py
payload={
        "embeds":[
         { ....
            }]}
```

join  [Discord Hivenode server](https://discord.gg/ucAQrZgMd).The attacks are just simulations

# Dashboard
 dash.ts fetches logs/attacks.json every 2s,parses,reverses so the latest becomes the newest .

<img width="1920" height="858" alt="hive-dash" src="https://github.com/user-attachments/assets/d30f4c8b-83c9-4e50-acd6-e66816c973de" />

** now with user friendly dashboard **
![dash2](./assets/dash2.png)

# Security
>[!WARNING]
 host.key -should be included in .gitignore

## To run
```bash
git clone https://github.com/migz-0day/hivenode.git
cd hivenode
pip install -r requirements.txt
npm install -g typescript
tsc
```
```bash
python3 lapot.py #Terminal 1             
python3 -m http.server 8000 #Terminal 2 
ssh test@127.0.0.1 -p 2222 #Terminal 3   
```

     or

```bash
python3 lapot.py #Terminal 1
python3 attack.py #Terminal 2
```     
attack.py performs an attack with the following 
```python:attack.py
127.0.0.1',port=2222,username='root',password='password123
``` 
in which you can change or perform a brute force after some modifications

<img width="1920" height="948" alt="hivedash" src="https://github.com/user-attachments/assets/b65cda0b-93f3-47c6-810b-45c5afc6ae86" />

## Discord

<img width="1920" height="805" alt="discordhiveattacks" src="https://github.com/user-attachments/assets/d7099bc9-490f-413b-95b5-dfc0406ad0fa" />




