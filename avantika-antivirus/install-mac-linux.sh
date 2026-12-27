#!/bin/sh
echo "Avantika Local Agent - macOS / Linux"
echo "Permission ke bina kuch install nahi hoga."
read -p "Chalau? yes/no: " ans
[ "$ans" = "yes" ] && python3 avantika_agent.py || echo "Band kar diya."
