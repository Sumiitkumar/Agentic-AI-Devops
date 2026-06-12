# A legacy image known to contain critical vulnerabilities
FROM ubuntu:22.04

RUN apt-get update && apt-get install -y \
    runc=1.1.12-0ubuntu1 \
    openssl=3.0.2-0ubuntu1 \
    && rm -rf /var/lib/apt/lists/*

CMD ["bash"]