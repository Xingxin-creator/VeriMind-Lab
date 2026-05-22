#!/usr/bin/env bash
set -e
cd "$(dirname "$0")/.."
zip -r ../VeriMind-Lab.zip . -x "*.DS_Store" "__pycache__/*"
