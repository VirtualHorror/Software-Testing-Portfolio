#!/usr/bin/env bash
set -e

echo "=================================================="
echo " Running Automated Test Suite: ParkSmart ITS"
echo "=================================================="

# 1. Run Pytest Suite
echo "[1/2] Executing Unit, API, BVA, ECT & Selenium Tests..."
pytest tests -v

# 2. Run Mutation Testing Analysis
echo ""
echo "[2/2] Executing Mutation Testing Suite..."
python3 mutation_testing.py

echo ""
echo "=================================================="
echo " All automated test runs completed successfully!"
echo "=================================================="
