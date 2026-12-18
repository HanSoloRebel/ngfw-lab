FROM cr.yandex/mirror/library/debian:12-slim

RUN apt update && \
    apt install -y --no-install-recommends \
        iproute2 \
        iptables \
        python3 \
        python3-yaml \
    && rm -rf /var/lib/apt/lists/*

COPY main.py policy.py utils.py /ngfw/
COPY --chmod=755 entrypoint.sh /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]
