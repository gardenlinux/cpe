FROM ghcr.io/gardenlinux/gardenlinux:latest
RUN apt-get update \
    && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends python3-pip \
    && rm -rf /var/lib/apt/lists/*
RUN python3 -m pip install --no-cache-dir nvdlib pygithub docopt --break-system-packages
COPY glrd.py /
COPY predict-cpe.py /
ENTRYPOINT ["python3", "/predict-cpe.py"]
