#!/bin/bash
export PYTHONPATH="$(pwd):$PYTHONPATH"
python -m clawmode_integration.cli
