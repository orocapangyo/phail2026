FROM sha256:b46ac5466ea53113cb7e0e55a7b617d30c697ddb1e654f050f5591da61a90c55

# Set PI05_CUBES_AND_BLOCKS_IN_BIN=0 at launch to run the yellow-only route.
RUN echo '3ecb3194c007a57ae6154610309126d2ef843f69219a5091dac7b71dd2a40ab4  /opt/molmobot/carton_server.py' | sha256sum -c - \
 && sed -i '/^def route_for(instruction):$/i\_BIN_SWITCH = os.environ.get("PI05_CUBES_AND_BLOCKS_IN_BIN", "1")\nif _BIN_SWITCH not in ("0", "1"):\n    raise ValueError("PI05_CUBES_AND_BLOCKS_IN_BIN must be 0 or 1")\n\n' /opt/molmobot/carton_server.py \
 && sed -i '/^def route_for(instruction):$/a\    if _BIN_SWITCH == "1" and " ".join(instruction.lower().split()).removesuffix(".") == "put all the cubes and blocks in the bin":\n        return "carton"' /opt/molmobot/carton_server.py
