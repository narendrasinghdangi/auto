#!/bin/bash

export PYTHONPATH=$(pwd)
source .venv/Scripts/activate
exec python main.py
wait