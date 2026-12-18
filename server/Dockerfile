FROM cr.yandex/mirror/library/python:3.12-slim

RUN apt update && \
    apt install -y --no-install-recommends \
        openssl \
    && rm -rf /var/lib/apt/lists/*

COPY main.py /server/
COPY --chmod=755 entrypoint.sh /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]
