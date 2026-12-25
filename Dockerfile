FROM ubuntu:22.04

# wisecow needs fortune, cowsay and netcat
RUN apt-get update \
    && apt-get install -y --no-install-recommends fortune-mod cowsay netcat-openbsd \
    && rm -rf /var/lib/apt/lists/*

# fortune and cowsay are installed in /usr/games
ENV PATH="/usr/games:${PATH}"

WORKDIR /app
COPY wisecow.sh .
RUN useradd -u 10001 -m wisecow \
    && chmod +x wisecow.sh \
    && chown -R wisecow:wisecow /app

USER wisecow
EXPOSE 4499

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD nc -z localhost 4499 || exit 1

CMD ["./wisecow.sh"]
