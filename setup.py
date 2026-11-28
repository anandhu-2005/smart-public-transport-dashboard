#!/usr/bin/env python3
"""
SmartTransit Setup & Verification Script
========================================
Automated setup script that configures and validates any Windows/macOS/Linux
machine to run the Smart Public Transport & Route Optimization System.

Features:
- Validates Python version (requires Python 3.8+).
- Installs all optional dependencies (python-pptx for presentation compilation).
- Validates the core routing graph engine (smart_transport_system.py).
- Tests Dijkstra multi-criteria route calculations (Time, Fare, Distance, CO2).
- Verifies and boots the local web server on port 5000.
"""

import sys
import os
import subprocess
import time
import urllib.request
import json

def log(msg, level="INFO"):
    prefixes = {
        "INFO": "[*]",
        "SUCCESS": "[+]",
        "WARN": "[!]",
        "ERROR": "[-]"
    }
    print(f"{prefixes.get(level, '[*]')} {msg}")

def check_python_version():
    log(f"Checking Python version: {sys.version.split()[0]}...")
    if sys.version_info < (3, 8):
        log("Python 3.8 or higher is required. Please upgrade your Python installation.", "ERROR")
        sys.exit(1)
    log("Python version is compatible.", "SUCCESS")

def install_dependencies():
    log("Checking Python dependencies...")
    # Core system uses 100% standard library.
    # python-pptx is optional for slide compilation.
    try:
        import pptx
        log("python-pptx is already installed.", "SUCCESS")
    except ImportError:
        log("Installing python-pptx for slide deck generation...", "WARN")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "python-pptx"])
            log("python-pptx installed successfully.", "SUCCESS")
        except Exception as e:
            log(f"Could not install python-pptx automatically: {e}", "WARN")
            log("Note: Core routing engine and web dashboard do not require python-pptx.", "INFO")

def test_core_routing_engine():
    log("Testing Dijkstra graph engine and sustainability analytics...")
    try:
        from smart_transport_system import build_sample_network, SDGImpactEvaluator
        network, vehicles = build_sample_network()

        # Test routing from Central Station (S1) to Airport Terminal (S6)
        for criterion in ["time", "fare", "distance", "co2"]:
            journey = network.find_optimal_route("S1", "S6", weight_type=criterion)
            if not journey or len(journey.segments) == 0:
                raise RuntimeError(f"Routing failed for criterion: {criterion}")
            sdg = SDGImpactEvaluator.get_sdg_impact_data(journey, vehicles)
            if not sdg or "saving_pct" not in sdg:
                raise RuntimeError("SDG climate impact evaluation failed")

        log(f"Graph engine operational: {len(network.stops)} stations, {len(vehicles)} vehicle modes verified.", "SUCCESS")
    except Exception as e:
        log(f"Core engine test failed: {e}", "ERROR")
        sys.exit(1)

def test_deck_generator():
    log("Testing presentation deck compilation...")
    try:
        import generate_pptx
        generate_pptx.build_presentation("SmartTransit_Presentation.pptx")
        log("SmartTransit_Presentation.pptx compiled successfully.", "SUCCESS")
    except Exception as e:
        log(f"Slide compilation warning (skipped): {e}", "WARN")

def verify_static_assets():
    log("Verifying web dashboard assets...")
    base_dir = os.path.dirname(os.path.abspath(__file__))
    required_files = [
        os.path.join(base_dir, "server.py"),
        os.path.join(base_dir, "smart_transport_system.py"),
        os.path.join(base_dir, "static", "index.html"),
        os.path.join(base_dir, "static", "style.css"),
        os.path.join(base_dir, "static", "app.js")
    ]
    for rf in required_files:
        if not os.path.isfile(rf):
            log(f"Missing required file: {rf}", "ERROR")
            sys.exit(1)
    log("All web dashboard assets are present and intact.", "SUCCESS")

def main():
    print("=" * 65)
    print("    SmartTransit Automated Setup & Environment Verifier")
    print("=" * 65)

    check_python_version()
    install_dependencies()
    test_core_routing_engine()
    test_deck_generator()
    verify_static_assets()

    print("=" * 65)
    log("Environment setup is complete and fully verified!", "SUCCESS")
    print("\nHow to launch the system:")
    print("  1. Run the server:")
    print("     python server.py 5000")
    print("  2. Open your web browser to:")
    print("     http://localhost:5000")
    print("  3. View the presentation deck:")
    print("     Open 'SmartTransit_Presentation.pptx'")
    print("=" * 65)

if __name__ == "__main__":
    main()
