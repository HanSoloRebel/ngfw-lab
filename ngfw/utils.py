"""Доп утилиты для администрирования NGFW"""

import subprocess
import json

def find_iface(subnet: str) -> str:
    ifaces = subprocess.run(["ip", "-j", "-4", "addr"], capture_output=True, text=True, check=True)
    for iface in json.loads(ifaces.stdout):
        for addr in iface.get("addr_info", []):
            if addr.get("local", "").startswith(subnet):
                return iface["ifname"]
    raise RuntimeError(f"interface for {subnet=} not found")
