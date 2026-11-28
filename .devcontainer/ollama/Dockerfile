FROM ollama/ollama:latest

# Build-time argument specifying the model list filename inside ./ollama
ARG MODELS_FILE=ollama-models.txt

# Copy the model configuration file and helper script into the image
COPY ./ollama/${MODELS_FILE} /tmp/ollama-models.txt
COPY ./ollama/pull-models.sh /usr/local/bin/pull-models.sh

# Make the pull script executable, start a temporary local Ollama daemon in the
# background, wait for it to bind its API port, pull every configured model,
# remove the temporary list file to keep the layer clean, and stop the temporary
# daemon cleanly before the build step finishes.
RUN chmod +x /usr/local/bin/pull-models.sh && \
    ollama serve & \
    SERVER_PID=$! && \
    sleep 3 && \
    /usr/local/bin/pull-models.sh /tmp/ollama-models.txt && \
    rm -f /tmp/ollama-models.txt && \
    kill "$SERVER_PID" && \
    wait "$SERVER_PID" || true
