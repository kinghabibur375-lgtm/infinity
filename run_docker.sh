#!/bin/bash
echo "🐳 Building Docker image for Infinity..."
docker build -t infinity-ai .
docker run -it infinity-ai
