"""Разбор политик policy.yaml и применение правил через iptables"""

from utils import find_iface
import subprocess
import yaml
import re

IP = re.compile(r"\d*.\d*.\d*.")

def apply_policy(path: str) -> None:
    with open(path) as f:
        policy =yaml.safe_load(f)

    wan_prefix = IP.match(policy["subnets"]["wan"]).group()
    iface_wan = find_iface(wan_prefix)

    default_action = policy["default_action"].upper()

    #reset iptables
    subprocess.run(["iptables", "-F", "FORWARD"], check=True)
    subprocess.run(["iptables", "-t", "nat", "-F"], check=True)

    #set default action
    subprocess.run(["iptables", "-P", "FORWARD", default_action], check=True)

    #set connection track
    subprocess.run(["iptables", "-A", "FORWARD", "-m", "conntrack",
                    "--ctstate", "ESTABLISHED,RELATED", "-j", "ACCEPT"], check=True)

    #policy compilation
    for rule in policy["rules"]:
        args = ["iptables", "-A", "FORWARD"]
        if "src" in rule and rule["src"] != "any":
            args += ["-s", rule["src"]]
        if "dst" in rule and rule["dst"] != "any":
            args += ["-d", rule["dst"]]
        if "proto" in rule and rule["proto"] != "any":
            args += ["-p", rule["proto"]]
        if "dport" in rule and rule["dport"] != "any":
            args += ["--dport", str(rule["dport"])]
        args += ["-j", rule["action"].upper()]
        subprocess.run(args, check=True)

    #nat
    for nat in policy["nat"]:
        args = ["iptables", "-t", "nat", "-A", "POSTROUTING"]
        if "src" in nat and nat["src"] != "any":
            args += ["-s", nat["src"]]
        if "dst" in nat and nat["dst"] != "any":
            args += ["-d", nat["dst"]]
        args += ["-o", iface_wan, "-j", nat["action"].upper()]
        subprocess.run(args, check=True)

    #mgmt accept
    subprocess.run(["iptables", "-P", "INPUT", "ACCEPT"], check=True)
    subprocess.run(["iptables", "-P", "OUTPUT", "ACCEPT"], check=True)
