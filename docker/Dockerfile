FROM ros:jazzy-ros-base

ENV DEBIAN_FRONTEND=noninteractive
WORKDIR /workspace

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3-pip \
    python3-pytest \
    && rm -rf /var/lib/apt/lists/*

COPY requirements-dev.txt .
RUN pip3 install --no-cache-dir --break-system-packages -r requirements-dev.txt

COPY . .
CMD ["pytest", "-v"]
