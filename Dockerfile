FROM python:3.13.5-alpine3.22
RUN python -m pip install nvdlib pygithub docopt
COPY glrd.py /
COPY predict-cpe.py /
ENTRYPOINT ["python3", "/predict-cpe.py"]
