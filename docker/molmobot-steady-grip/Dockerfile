# Local config ID of the 19:24 carton image, phail-local/team-best-carton:mmap-dec09.
FROM sha256:0f10fd1667464fb4a63eec77987d0a6d95d2c39c9e81c1cac0458d58d064357c

# Use four more model predictions when their grip command is stable throughout.
# A predicted opening after measured closure still takes the parent's release path.
RUN echo '0ed440783238696a8af666f411217752e7a7c2d534875383378392da190fdcb5  /opt/molmobot/bot_worker.py' | sha256sum --check - \
    && sed -i \
       -e 's/^    # Requiring measured closure avoids lengthening the initial approach\.$/    # Extend stable motion and retain the original window around grip changes./' \
       -e 's/^    end = 8$/    end = 12 if (closed[:12] == closed[0]).all() else 8/' \
       /opt/molmobot/bot_worker.py
