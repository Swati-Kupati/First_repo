
# Use Ubuntu as the base image
FROM ubuntu:22.04

# Set working directory
WORKDIR /app

# Install required application packages
RUN apt-get update && apt-get install -y \
    fortune-mod \
    cowsay \
    netcat-openbsd \
    && rm -rf /var/lib/apt/lists/*

# Copy application source code
COPY wisecow.sh /app/wisecow.sh

# Give execution permission
RUN chmod +x /app/wisecow.sh

# Expose application port
EXPOSE 4499

# Start the Wisecow application
CMD ["bash", "/app/wisecow.sh"]
