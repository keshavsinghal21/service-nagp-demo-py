
FROM registry.access.redhat.com/ubi10/python-312-minimal
USER root

WORKDIR /app

COPY --chown=1000:0 . /app

# Install Python dependencies
# we can use 'RUN pip install . --no-cache-dir' it will use pyproject.toml and install dependencies from it.

RUN python -m pip install --upgrade pip && \
    pip install --no-cache-dir \
    -r requirements.txt

EXPOSE 8080

# Switch to non-root user
USER 1000

CMD ["python", "src/main.py"]