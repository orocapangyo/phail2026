# Config of the official 43.33% team-best image, registry digest b679f1d9…f53a.
FROM sha256:1ab56721a518c8f81cd980b22098a20d19533d161323f6e7afa0eb5ed6cc9642

# Use four additional model predictions during a stable grip. Preserve the
# parent's shorter replanning window and release logic around grip changes.
RUN echo '0ed440783238696a8af666f411217752e7a7c2d534875383378392da190fdcb5  /opt/molmobot/bot_worker.py' | sha256sum --check - \
    && sed -i \
       -e 's/^    # Requiring measured closure avoids lengthening the initial approach\.$/    # Extend stable motion and retain the original window around grip changes./' \
       -e 's/^    end = 8$/    end = 12 if (closed[:12] == closed[0]).all() else 8/' \
       /opt/molmobot/bot_worker.py
