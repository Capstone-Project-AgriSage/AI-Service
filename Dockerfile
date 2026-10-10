# Inference service only (no training code, no dataset). CPU build: MobileNet-class models answer in tens of
# milliseconds on a CPU, so the demo machine needs no GPU.
#
#   docker build -t agrisage-ai .
#   docker run --rm -p 8001:8001 -e AI_API_KEY=change-me \
#       -v "$PWD/artifacts/agrisage-rice-classifier-0.1.0:/models/current:ro" agrisage-ai
FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    AI_ARTIFACT_DIR=/models/current \
    AI_DEVICE=cpu

WORKDIR /app

COPY requirements.txt .
RUN pip install torch==2.14.1 torchvision==0.29.1 --index-url https://download.pytorch.org/whl/cpu \
 && pip install -r requirements.txt

COPY agrisage_ai ./agrisage_ai

RUN useradd --create-home --uid 10001 app
USER app

EXPOSE 8001
HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
  CMD python -c "import urllib.request,sys; sys.exit(0 if urllib.request.urlopen('http://127.0.0.1:8001/health', timeout=4).status == 200 else 1)"

CMD ["uvicorn", "agrisage_ai.service.main:app", "--host", "0.0.0.0", "--port", "8001"]
