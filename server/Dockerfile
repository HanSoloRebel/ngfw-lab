FROM cr.yandex/mirror/library/python:3.12-slim

RUN apt update && \
    apt install -y --no-install-recommends \
        openssl \
    && rm -rf /var/lib/apt/lists/*

COPY main.py /server/main.py
COPY --chmod=755 entrypoint.sh /entrypoint.sh

WORKDIR /server

ENTRYPOINT ["/entrypoint.sh"]
