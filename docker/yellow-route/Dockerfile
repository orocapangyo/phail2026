# Build with --build-context pi-params=/path/to/pack_pi.py-output.
ARG PI_IMAGE=robertchoi0631/pi05-droid:v1
ARG BASE_IMAGE=robertchoi0631/molmoact2-droid-steps5:molmobot-task-route-explicit-v1
FROM ${PI_IMAGE} AS openpi
FROM ${BASE_IMAGE}
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
RUN --mount=from=openpi,source=/,target=/donor \
    set -eu; \
    cd /donor; \
    tar cf - --exclude='.venv/lib/python3.11/site-packages/nvidia' \
        .venv openpi root/.local/share/uv/python/cpython-3.11*-linux-x86_64-gnu \
        opt/positronic/openpi-data | tar xf - -C /; \
    site=/.venv/lib/python3.11/site-packages/nvidia; mkdir -p "$site"; \
    cp -a /donor"$site"/cuda_nvcc "$site"/; \
    for pkg in /donor"$site"/*; do \
        name=$(basename "$pkg"); \
        if [[ ! -e "$site/$name" ]]; then ln -s "/positronic/.venv/lib/python3.13/site-packages/nvidia/$name" "$site/$name"; fi; \
    done; \
    mkdir -p /usr/local/cuda/nvvm /usr/local/cuda/bin; \
    cp -a /donor/usr/local/cuda-12.4/nvvm/libdevice /usr/local/cuda/nvvm/; \
    cp -a /donor/usr/local/cuda-12.4/bin/ptxas /usr/local/cuda/bin/; \
    mkdir -p /opt/pi05/0; \
    cp -a /donor/opt/positronic/checkpoints/pi05_droid_jointpos/0/assets /opt/pi05/0/
COPY --from=pi-params . /opt/pi05/0/params
COPY route.py yellow_server.py pi_worker.py prepare_bot.py start.sh /opt/molmobot/
RUN /positronic/.venv/bin/python /opt/molmobot/prepare_bot.py
ENTRYPOINT ["/bin/bash", "/opt/molmobot/start.sh"]
