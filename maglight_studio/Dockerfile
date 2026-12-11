# Debian-based Python image on purpose: the Supervisor's default BUILD_FROM
# (ghcr.io/home-assistant/base) is Alpine without Python, so it is not used.
FROM python:3.12-slim-bookworm

# Upstream Maglight Studio to package: commit 291eb5d (after v0.2), pinned by
# commit so a moved tag can't change what gets built (bump with the app version)
ARG MAGLIGHT_REF=291eb5d52cf40807f5fdce6f28f8d6d86099adcc

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 DATA_DIR=/data
WORKDIR /srv

ADD https://codeload.github.com/drachul/maglight-studio/tar.gz/${MAGLIGHT_REF} /tmp/src.tar.gz
RUN set -eux; \
    mkdir /tmp/src; \
    tar -xzf /tmp/src.tar.gz -C /tmp/src --strip-components=1; \
    pip install --no-cache-dir -r /tmp/src/requirements.txt; \
    mv /tmp/src/app /srv/app; \
    rm -rf /tmp/src /tmp/src.tar.gz; \
    # Ingress serves the UI under /api/hassio_ingress/<token>/, so make the
    # UI's absolute /api/ and /static/ URLs relative to the page.
    sed -i -E 's#(["'"'"'`])/(api|static)/#\1\2/#g' /srv/app/static/*.html /srv/app/static/*.js; \
    ! grep -nE '["'"'"'`]/(api|static)/' /srv/app/static/*.html /srv/app/static/*.js

COPY run.py /srv/run.py

EXPOSE 8099
CMD ["python", "/srv/run.py"]

LABEL io.hass.type="addon" io.hass.version="0.3.0"
