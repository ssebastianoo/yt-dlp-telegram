FROM node:current-slim AS node

FROM python:3.11-slim

RUN apt-get update && \
    apt-get install -y --no-install-recommends ffmpeg && \
    rm -rf /var/lib/apt/lists/*

# Node (current release) for solving YouTube JS challenges
COPY --from=node /usr/local/bin/node /usr/local/bin/node

WORKDIR /app

ENV DATA_DIR="/app/data"

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Keep yt-dlp (and its JS challenge solver) current. BuildKit re-fetches remote
# ADD sources on every build and invalidates the cache when the content changes,
# so this layer only re-runs when a new yt-dlp release is published on PyPI.
ADD https://pypi.org/pypi/yt-dlp/json /tmp/yt-dlp-release.json
RUN pip install --no-cache-dir -U --upgrade-strategy eager "yt-dlp[default,curl-cffi]"

COPY main.py .

CMD ["python", "main.py"]
