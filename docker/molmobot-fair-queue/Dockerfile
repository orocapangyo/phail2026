FROM sha256:bf4900e98b8aa421c71dc969e3e2ee7fe3e75b1fa7461d73b8e84a8d813e352b
COPY resident_queue.py /positronic/positronic/offboard/resident_queue.py
COPY install_queue.py /tmp/install_resident_queue.py
RUN echo '166cec50854426ea7e1c392e98c53014aa8d9f743e01152fdbb7d678225b8f1c  /positronic/positronic/offboard/server.py' | sha256sum -c - \
 && echo '770b42dc5de4ff39c8fb2deb7863c67b3effd9749af015949185a246a13fe381  /opt/molmobot/carton_server.py' | sha256sum -c - \
 && /positronic/.venv/bin/python /tmp/install_resident_queue.py
