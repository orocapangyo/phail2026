# Parent is the team's original image (38 shared layers) plus the cached OpenPI dependencies and weights.
FROM sha256:23bf01fd16dc73c5f23d775e341318a226797598db079136084f0ebbac13e019
COPY home_route.py session_routes.py h3_server.py pi_worker.py install.py /opt/molmobot/
RUN /positronic/.venv/bin/python /opt/molmobot/install.py \
 && sed -i 's| -u hybrid.py$| -u h3_server.py "$@"|' /opt/molmobot/start.sh
