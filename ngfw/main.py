"""Управление NGFW
применение правил описанных в policy.yaml
"""

import threading
from policy import apply_policy
import os

POLICY = os.environ["POLICY"]

if __name__ == "__main__":
    apply_policy(POLICY)
    threading.Event().wait()
