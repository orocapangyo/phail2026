# Base A contains the three frozen policy workers and the Positronic runtime.
FROM docker.io/robertchoi0631/molmoact2-droid-steps5@sha256:0a3d382d74ce50f563ca27a72186dc460ad6b21657e82a097875d4dd481e02e4
COPY parent/vision.py parent/learned.py parent/skill_queue.py parent/h3_server.py parent/skills.npz /opt/molmobot/
COPY policy/extension.py policy/h3_server.py policy/extensions.npz /opt/molmobot/
