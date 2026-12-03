# See here for image contents: https://github.com/devcontainers/images/tree/main/src/python
# Available image variants: https://github.com/devcontainers/templates/blob/main/src/python/devcontainer-template.json
ARG VARIANT="3"
FROM mcr.microsoft.com/devcontainers/python:1-${VARIANT}-bookworm

RUN rm -f /etc/apt/sources.list.d/yarn.list

# Install the JDK required by the Kotlin Jupyter kernel.
RUN apt-get update && export DEBIAN_FRONTEND=noninteractive \
    && apt-get -y install --no-install-recommends openjdk-17-jdk-headless \
    && rm -rf /var/lib/apt/lists/*
ENV JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64

# Create directory and set permission.
RUN mkdir /home/vscode/dev \ 
    && chown -R vscode:vscode /home/vscode/dev

# Install dev requirements
COPY ./dev/requirements_dev.txt /tmp/pip-tmp/
RUN pip3 --disable-pip-version-check --no-cache-dir install --upgrade -r /tmp/pip-tmp/requirements_dev.txt \
   && rm -rf /tmp/pip-tmp

# [Option] Download Kotlin LSP for VS Code
ARG DOWNLOAD_KOTLIN_LSP="true"
ARG KOTLIN_LSP_VERSION="0.253.10629"
RUN if [ "${DOWNLOAD_KOTLIN_LSP}" = "true" ]; then su vscode -c "cd /home/vscode && curl -L https://download-cdn.jetbrains.com/kotlin-lsp/${KOTLIN_LSP_VERSION}/kotlin-${KOTLIN_LSP_VERSION}.vsix -o kotlin-lsp.vsix"; fi
