ARG BASE_IMAGE=robertchoi0631/molmoact2-droid-steps5@sha256:9e89284f054f34039d6f721cb987a6a38fa44b3b6709ef0d7df3e1d1846cfdfd
FROM ${BASE_IMAGE}
COPY resident_server.py residency.py pi_residency.py install_worker.py start.sh /opt/molmobot/
RUN /positronic/.venv/bin/python /opt/molmobot/install_worker.py
