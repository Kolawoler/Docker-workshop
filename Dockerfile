FROM python:3.13.11-slim 
#copying uv from official UV image
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/ 

WORKDIR /code
ENV PATH="/code/.venv/bin:$PATH"
 
COPY pyproject.toml .python-version uv.lock ./
RUN uv sync --locked


COPY Ingest_data.py /.

 

RUN pip install pandas pyarrow



COPY pipeline.py .

WORKDIR /code
ENTRYPOINT [ "python", "Ingest.py"]