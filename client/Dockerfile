FROM cr.yandex/mirror/library/python:3.12-slim

RUN apt update && \
    apt install -y --no-install-recommends \
        iproute2 \
        curl \
    && rm -rf /var/lib/apt/lists/*

COPY --chmod=755 entrypoint.sh /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]
