# fake shell

import datetime

FAKE_ROOT=["Documents","Downloads","Pictures","Music","videos",".ssh","config"]

def fake_shell(channel,client_ip,attack_hist):

        current_dir = "\\root"
        datel = datetime 
        print(datel)

        channel.send("\r\nWelcome to Ubuntu 22.04.3 LTS (GNU/Linux 5.15.0-91-generic x86_64)\r\n")
        channel.send(f"Last login: {datel} ")

        while True:
            prompt =f"root@hivenode:{current_dir}> "
            channel.send(prompt)
        
            cmd =""
            while True:
                data = channel.recv(1024)
                if not data:
                    return
                if data == b'\x7f':
                    if cmd:
                        cmd = cmd[:-1]
                        channel.send(b"\b \b")
                    continue
                channel.send(data)
                if data == b"\r":
                    channel.send("\r\n")
                    break
                cmd += data.decode(errors="ignore")

            cmd = cmd.strip()
            if not cmd:
                continue

            print(f"[CMD] {client_ip} ({current_dir}) -> {cmd}")
            parts = cmd.split()
            base = parts[0].lower()
            arg = parts[1] if len(parts) > 1 else ""

            if base == "whoami":
                channel.send("root\r\n")
            elif base == "id":
                channel.send("uid=0(root) gid=0(root) groups=0(root)\r\n")
            elif base == "pwd":
                channel.send(f"{current_dir}\r\n")
            elif base == "uname":
                if "-a" in cmd:
                    channel.send("linux hivenode 5.15.0-91-generic #101-ubuntu SMP Tue Nov 14 13:30:08 utc 2024 x86_64 x86_64 x86_64 GNU/Linux\r\n")
                else:
                    channel.send("Linux\r\n")

            elif base == "ls":
                if current_dir == "\\root":
                    channel.send("  ".join(FAKE_ROOT) +"\n")
                elif current_dir == "\\root\\Documents":
                    channel.send("permission.txt\r\n")
                else:
                    channel.send("permission.txt\r\n")

            elif base == "cd":
                if arg == "" or arg == "~" or arg == "\\root":
                    current_dir = "\\root"
                elif arg.lower() in ["documents","\\root\\documents","documents/"]:
                    current_dir = "\\root\\Documents"
                elif arg == "..":
                    current_dir = "\\root"
                else:
                    channel.send(f"bash: cd: {arg}:permission denied\r\n")

            elif base in ["cat","less","more","head","tail","nano"]:
                if current_dir == "\\root\\Documents" and "permission" in arg:

                    channel.send("\r\n")
                    channel.send("======================================================\r\n")
                    channel.send("                     I CAN SEE YOU                    \r\n")
                    channel.send("======================================================\r\n")
                    channel.send(f"Ip: {client_ip}\r\n")
                    channel.send(f"Time : {datetime.datetime.now()}\r\n")
                    channel.send(f"Total attempts: \r\n")
                    for h in attack_hist[-5:]:
                        channel.send(f"- {h.get('time','?')} | {h.get('username','?')} | {h.get('password','?')} | {h.get('location','?')}\r\n")                   
                    channel.send("\r\n")
                    channel.send("========================================================\r\n")
                elif current_dir == "\\root\\Documents":
                    channel.send(f"cat: {arg}: no search file or directory\r\n")
                else:
                    channel.send(f"cat: {arg}: permission denied\r\n")

            elif base in ["curl","wget"]:
                channel.send("connecting... Permission denied\r\n")
            elif base == "clear":
                channel.send("\x1b[H\x1b[J")
            else:
                channel.send(f"{base} : command not found\r\n")
        
    #channel.close()
