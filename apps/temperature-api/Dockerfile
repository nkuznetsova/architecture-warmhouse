FROM python:3.12-slim

# Install app python requirements.
COPY requirements.txt /tmp/

RUN \
    pip install --no-deps -r /tmp/requirements.txt \
    && rm -rf \
        /tmp/*requirements.txt \
        /var/tmp/* \
        /root/.cache

WORKDIR /temperature-api

COPY . /temperature-api

CMD ["python", "main.py"]
