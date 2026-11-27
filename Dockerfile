FROM ghcr.io/gardenlinux/gardenlinux:latest
RUN apt update
RUN DEBIAN_FRONTEND=noninteractive apt install python3-pip -y
RUN python3 -m pip install nvdlib pygithub docopt --break-system-packages
COPY glrd.py /
COPY predict-cpe.py /
ENTRYPOINT ["python3", "/predict-cpe.py"]
