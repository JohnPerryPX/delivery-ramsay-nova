# NOTE: make the build context the root of the project

FROM ghcr.io/astral-sh/uv:python3.10-bookworm-slim

ARG COMPONENT_DIRECTORY
WORKDIR /app/${COMPONENT_DIRECTORY}

RUN apt-get update && \
    apt-get install -y ffmpeg libsm6 libxext6 && \
    rm -rf /var/lib/apt/lists/*

# Set location of artifactory credentials
ENV NETRC=/run/secrets/.netrc

# Copy the commons library (if it exists)
# TODO: it would be nice to not invalidate the dependency cache every time the commons library changes
COPY libraries/ /app/libraries/

# Install python dependencies (using cache)
RUN --mount=type=cache,target=.cache/uv \
    --mount=type=secret,id=.netrc \
    --mount=type=bind,source=${COMPONENT_DIRECTORY}/pyproject.toml,target=/app/${COMPONENT_DIRECTORY}/pyproject.toml \
    --mount=type=bind,source=${COMPONENT_DIRECTORY}/uv.lock,target=/app/${COMPONENT_DIRECTORY}/uv.lock \
    uv sync --compile-bytecode --no-install-project --locked

# Copy only the specific component
COPY ${COMPONENT_DIRECTORY}/ /app/${COMPONENT_DIRECTORY}


# Sync the project
RUN --mount=type=cache,target=.cache/uv \
    --mount=type=secret,id=.netrc \
    uv sync --locked --compile-bytecode


ENTRYPOINT ["uv", "run"]