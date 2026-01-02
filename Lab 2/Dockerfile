FROM python:3.9-slim-bullseye

RUN apt-get update

RUN pip install flask pycryptodome

# Add application
WORKDIR /server

COPY crypto.py .
COPY server.py .

# Expose the port
EXPOSE 5000

# Switch to use a non-root user from here on
USER nobody

# Start the python application
CMD ["python", "server.py"]