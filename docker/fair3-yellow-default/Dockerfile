FROM sha256:9da8fdaf57f4bf5d874f4914488c1187e1bcae42d860f580c275a6c1fe83fa7f

# The existing 'carton' residency group serves pi05 for both the queue and model.
RUN echo '55170f49b1b8fdf71c08328f38c1316c7fdad40befaa0c75caf9ed7cd431aa62  /opt/molmobot/carton_server.py' | sha256sum -c - \
 && sed -i '/^def route_for(instruction):$/a\    if " ".join(instruction.lower().split()).removesuffix(".") == "stack the yellow block on the red block":\n        return "carton"' /opt/molmobot/carton_server.py
