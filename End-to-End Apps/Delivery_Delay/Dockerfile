# BASE IMAGE
FROM python:3.12-slim

# LINUX LIBRARIES
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgomp1 \
    graphviz \
    && rm -rf /var/lib/apt/lists/*

# METADATA
LABEL org.opencontainers.author = "Mohammed Ayan Syed" \
      org.opencontainers.version = "1.0" \
      org.opencontainers.description = "API for late Delivery"

# WORKDIR
WORKDIR /APP

# DEPENDENCIES
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# COPYING FILES
COPY . .

# ADD USER
RUN useradd -m VIEWER


# SWITCH USER
USER VIEWER

# ENTRYPOINT
ENTRYPOINT ["uvicorn","APP.API:app"]

# EXPOSE POINT
EXPOSE 8000

# HEALTHCHECK
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
CMD python -c "import urllib.request ; urllib.request.urlopen('http://localhost:8000/')" || exit 1

# START POINT
CMD ["--host","0.0.0.0","--port","8000"]