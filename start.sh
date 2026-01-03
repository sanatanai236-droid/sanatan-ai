#!/usr/bin/env bash

# Start FastAPI in background
uvicorn app:app --host 0.0.0.0 --port 8000 &

# Start Streamlit (bind to Render port)
streamlit run streamlit_app.py \
  --server.port $PORT \
  --server.address 0.0.0.0
