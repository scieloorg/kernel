FROM python:3.13-slim-trixie AS build
WORKDIR /src
RUN apt-get update && apt-get install -y --no-install-recommends git
RUN python -m venv /opt/kernel
ENV PATH="/opt/kernel/bin:$PATH"
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && pip install --no-cache-dir -r requirements.txt
COPY pyproject.toml setup.py README.md LICENSE ./
COPY documentstore/ documentstore/
RUN pip install --no-cache-dir . && pip check && pip uninstall -y pip

FROM python:3.13-slim-trixie
RUN python -m pip uninstall -y pip
COPY --from=build /opt/kernel /opt/kernel
COPY production.ini /app/config.ini
WORKDIR /app
ENV PATH="/opt/kernel/bin:$PATH" PYTHONUNBUFFERED=1
USER nobody
CMD ["gunicorn", "documentstore.wsgi:application", "--bind", "0.0.0.0:6543", "--workers=3", "--worker-class=gevent", "--timeout=1000", "--worker-connections=1000", "--log-level", "DEBUG"]
