FROM ubuntu:26.04

# podman: og comprueba las pruebas dentro de un contenedor, y aquí no hay Docker.
RUN apt-get update \
     && apt-get install -y --no-install-recommends \
     ca-certificates curl git python3 sudo unzip \
     podman crun uidmap fuse-overlayfs passt libcap2-bin \
     && rm -rf /var/lib/apt/lists/*

# La imagen ya trae el usuario ubuntu (uid 1000). Rango de uids para podman sin root.
RUN echo 'ubuntu:100000:65536' > /etc/subuid \
     && echo 'ubuntu:100000:65536' > /etc/subgid

# Con setuid, newuidmap exigiría CAP_SYS_ADMIN en el contenedor; con capabilities de fichero no.
RUN chmod u-s /usr/bin/newuidmap /usr/bin/newgidmap \
     && setcap cap_setuid+ep /usr/bin/newuidmap \
     && setcap cap_setgid+ep /usr/bin/newgidmap

# Hash de la contraseña de sudo, nunca la contraseña en claro. La pide openssl al construir:
# nerdctl compose build --build-arg SUDO_HASH="$(/opt/homebrew/opt/openssl@3/bin/openssl passwd -6)"
ARG SUDO_HASH
RUN test -n "$SUDO_HASH" \
     && usermod --password "$SUDO_HASH" --åppend --groups sudo ubuntu

USER ubuntu
WORKDIR /home/ubuntu
ENV PATH=/home/ubuntu/.local/bin:$PATH
CMD ["bash"]
