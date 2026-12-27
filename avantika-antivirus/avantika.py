#!/usr/bin/env python3
"""Avantika Local Agent - defensive PC check. Read-only, consent first.
Windows, macOS, Linux. No data is sent anywhere."""
import platform, socket, sys

def ask():
    print("Avantika Local Agent")
    print("Ye sirf check karega, kuch delete ya change nahi karega.")
    ans = input("Permission hai? yes/no: ").strip().lower()
    return ans in ("yes", "y", "ha", "haan")

def open_ports():
    common = [21,22,23,25,53,80,110,135,139,443,445,3389,5900,8080]
    found = []
    for p in common:
        s = socket.socket(); s.settimeout(0.2)
        if s.connect_ex(("127.0.0.1", p)) == 0:
            found.append(p)
        s.close()
    return found

def main():
    if not ask():
        print("Theek hai, band kar diya."); return
    print("System:", platform.system(), platform.release())
    print("Machine:", platform.machine())
    print("Python:", sys.version.split()[0])
    ports = open_ports()
    print("Open common ports:", ports if ports else "koi nahi mila")
    risk = 20 + len(ports) * 8
    if 23 in ports or 3389 in ports or 445 in ports:
        risk += 20
    risk = min(risk, 95)
    print(f"Hack Risk estimate: {risk}% (estimate hai, guarantee nahi)")
    print("Salah: updates on rakho, antivirus/firewall on, strong password + 2FA, unknown apps hatao.")

if __name__ == "__main__":
    main()
