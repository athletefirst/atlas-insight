FROM ollama/ollama:latest

# Build-time argument specifying the model list filename inside ./ollama
ARG MODELS_FILE=ollama-models.txt

# Copy the model configuration file and helper script into the image
COPY ./ollama/${MODELS_FILE} /etc/ollama/ollama-models.txt
COPY ./ollama/pull-models.sh /usr/local/bin/pull-models.sh

RUN chmod +x /usr/local/bin/pull-models.sh
