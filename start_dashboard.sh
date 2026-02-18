#!/bin/bash
trap "kill 0" EXIT
uvicorn livebench.api.server:app --host 0.0.0.0 --port 8000 &
cd frontend && npm start &
wait
