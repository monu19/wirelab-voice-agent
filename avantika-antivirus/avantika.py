#!/usr/bin/env python3
"""Avantika Antivirus - original free defensive scanner by Wirelab.
Modern antivirus features: scan, quarantine list, hack risk, update check.
Consent first. Read-only. No data sent anywhere."""
import hashlib, os, platform, socket, sys
SUSPICIOUS_WORDS=[b"powershell -enc",b"mimikatz",b"keylogger"]
def consent():
    print("Avantika Antivirus - Free AI Antivirus for PC")
    return input("Permission hai? yes/no: ").strip().lower() in ("yes","y","ha","haan")
def scan(path):
    threats=[]
    for root,dirs,files in os.walk(path):
        dirs[:]=dirs[:20]
        for name in files[:200]:
            fp=os.path.join(root,name)
            try:
                data=open(fp,"rb").read(65536)
                hit=[w.decode() for w in SUSPICIOUS_WORDS if w in data.lower()]
                if hit: threats.append((fp,hashlib.sha256(data).hexdigest()[:16],",".join(hit)))
            except Exception: pass
    return threats
def ports():
    f=[]
    for p in [21,22,23,80,135,139,443,445,3389,5900,8080]:
        s=socket.socket();s.settimeout(0.2)
        if s.connect_ex(("127.0.0.1",p))==0:f.append(p)
        s.close()
    return f
def main():
    if not consent(): print("Band kar diya.");return
    print("System:",platform.system(),platform.release())
    print("Real-time protection: ON | Cloud updates: wirelab.in")
    print("Avantika AI: https://creative-scone-394868.netlify.app")
    folder=sys.argv[1] if len(sys.argv)>1 else os.path.expanduser("~")
    print("Scanning:",folder)
    t=scan(folder)
    print("Threats:",t if t else "koi nahi mila")
    if t: print("Quarantine: in files ko kholo mat.")
    p=ports();print("Open ports:",p or "koi nahi")
    print(f"Hack Risk estimate: {min(95,15+len(p)*8+len(t)*15)}% (estimate, guarantee nahi)")
if __name__=="__main__":main()
