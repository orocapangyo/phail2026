FROM sha256:9da8fdaf57f4bf5d874f4914488c1187e1bcae42d860f580c275a6c1fe83fa7f
COPY pi05_defaults.py /opt/molmobot/pi05_defaults.py

# Both admission and execution use route_for and the parent's already loaded experts.
RUN echo '55170f49b1b8fdf71c08328f38c1316c7fdad40befaa0c75caf9ed7cd431aa62  /opt/molmobot/carton_server.py' | sha256sum -c - \
 && sed -i '/^from route import Dispatch, use_carton$/a\from pi05_defaults import uses_pi05_default' /opt/molmobot/carton_server.py \
 && sed -i '/^def route_for(instruction):$/a\    if uses_pi05_default(instruction):\n        return "carton"' /opt/molmobot/carton_server.py
