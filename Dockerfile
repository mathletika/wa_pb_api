FROM python:3.10-slim

# Alaprendszer és Chrome/Chromedriver
RUN apt-get update && apt-get install -y --no-install-recommends \
    chromium \
    chromium-driver \
    fonts-liberation \
    wget \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Munkakönyvtár
WORKDIR /app

# Függőségek
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# App fájlok
COPY . .

# A Selenium számára hasznos env-ek (gyakori defaultok)
ENV CHROME_BIN=/usr/bin/chromium
ENV CHROMEDRIVER=/usr/bin/chromedriver

# Render/Railway $PORT változót ad; fallback 8000
ENV PORT=8000

# Gunicorn indítás (Flask app: api:app)
CMD ["sh", "-c", "gunicorn -w 2 -k gthread --threads 2 -t 120 -b 0.0.0.0:${PORT} api:app"]
