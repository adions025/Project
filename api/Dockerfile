FROM registry.access.redhat.com/ubi9/python-311

ARG sekenv

ENV PATH=$HOME/.local/bin/:$PATH \
    PYTHONUNBUFFERED=1 \
    PYTHONIOENCODING=UTF-8 \
    PIP_NO_CACHE_DIR=off \
    SEK=$sekenv

USER 0

# Dependencias del sistema
RUN dnf install -y gcc gcc-c++ openssl unixODBC unixODBC-devel && \
    dnf clean all

ADD . /app
WORKDIR /app

# Dependencias
RUN pip install --upgrade pip setuptools && \
    pip install --no-cache-dir -r requirements.txt

# cifrado de configuración
#RUN python crp.py -k $sekenv
RUN if [ -n "$sekenv" ]; then python crp.py -k "$sekenv"; else python crp.py; fi

# Archivos no necesarios
RUN rm -f /app/Dockerfile /app/README.md /app/requirements.txt /app/src/configuration/configuration.json /app/crp.py && \
    rm -rf /app/test

# Entrypoint
RUN sed -i 's/\r//' entrypoint.sh && \
    chmod +x entrypoint.sh && \
    chmod 766 /etc/passwd

ENTRYPOINT ["/app/entrypoint.sh"]

EXPOSE 8000
USER 1001

