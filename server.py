"""
Smart Public Transport & Route Optimization - Web Server
=========================================================
A robust Python HTTP server interfacing with smart_transport_system.py.
Zero external dependencies required (uses standard library http.server).
"""

import sys
import os
import json
import mimetypes
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

# Import the core domain models and sample network builder
from smart_transport_system import (
    TransportNetwork,
    Vehicle,
    Stop,
    RouteSegment,
    Journey,
    SDGImpactEvaluator,
    build_sample_network
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")

# Global transit system state
network_instance, available_vehicles = build_sample_network()

# Pre-defined node coordinate suggestions for nice map layout
DEFAULT_COORDINATES = {
    "S1": {"x": 160, "y": 280},  # Central Station
    "S2": {"x": 420, "y": 140},  # Tech Park
    "S3": {"x": 300, "y": 420},  # City Hospital
    "S4": {"x": 520, "y": 460},  # University Campus
    "S5": {"x": 680, "y": 300},  # Greenfield Suburb
    "S6": {"x": 860, "y": 160},  # Airport Terminal
}

def get_network_payload():
    """Generates structured network data including nodes, links, and vehicle catalog."""
    global network_instance, available_vehicles
    net_dict = network_instance.to_dict()

    # Enrich stops with visual layout coordinates
    enriched_stops = []
    for s in net_dict["stops"]:
        coords = DEFAULT_COORDINATES.get(s["id"], {
            "x": 200 + (hash(s["id"]) % 600),
            "y": 150 + ((hash(s["id"]) // 10) % 350)
        })
        enriched_stops.append({
            "id": s["id"],
            "name": s["name"],
            "x": coords["x"],
            "y": coords["y"]
        })

    # Available vehicles catalog
    vehicles_data = [
        {
            "id": v.vehicle_id,
            "name": v.name,
            "type": v.vehicle_type,
            "emission_factor": v.emission_factor,
            "base_fare_rate": v.base_fare_rate,
            "avg_speed_kmh": v.avg_speed_kmh
        }
        for v in available_vehicles
    ]

    return {
        "stops": enriched_stops,
        "connections": net_dict["connections"],
        "vehicles": vehicles_data,
        "total_stops": len(network_instance.stops),
        "total_connections": sum(len(segs) for segs in network_instance.adjacency.values()) // 2
    }


class TransportApiHandler(SimpleHTTPRequestHandler):
    """Handles static files and API requests for the Smart Transport Dashboard."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=STATIC_DIR, **kwargs)

    def _send_json(self, status_code: int, data: dict):
        response_bytes = json.dumps(data, indent=2).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(response_bytes)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        self.wfile.write(response_bytes)

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/api/network":
            self._send_json(200, get_network_payload())
            return

        if path == "/api/vehicles":
            vehicles_data = [
                {
                    "id": v.vehicle_id,
                    "name": v.name,
                    "type": v.vehicle_type,
                    "emission_factor": v.emission_factor,
                    "base_fare_rate": v.base_fare_rate,
                    "avg_speed_kmh": v.avg_speed_kmh
                }
                for v in available_vehicles
            ]
            self._send_json(200, {"vehicles": vehicles_data})
            return

        if path == "/api/reset":
            network_instance, available_vehicles = build_sample_network()
            DEFAULT_COORDINATES.clear()
            DEFAULT_COORDINATES.update({
                "S1": {"x": 160, "y": 280},
                "S2": {"x": 420, "y": 140},
                "S3": {"x": 300, "y": 420},
                "S4": {"x": 520, "y": 460},
                "S5": {"x": 680, "y": 300},
                "S6": {"x": 860, "y": 160},
            })
            self._send_json(200, {
                "message": "Network reset to default topology",
                "network": get_network_payload()
            })
            return

        # Fallback to serving static files (index.html, style.css, app.js, etc.)
        if path == "/" or path == "":
            self.path = "/index.html"
        return super().do_GET()

    def do_POST(self):
        parsed = urlparse(self.path)
        path = parsed.path

        try:
            content_length = int(self.headers.get("Content-Length", 0))
            body_bytes = self.rfile.read(content_length) if content_length > 0 else b"{}"
            payload = json.loads(body_bytes.decode("utf-8")) if body_bytes else {}
        except Exception as e:
            self._send_json(400, {"error": f"Invalid JSON payload: {str(e)}"})
            return

        global network_instance, available_vehicles

        if path == "/api/route":
            # Find route between origin and destination under chosen criteria
            origin_id = payload.get("origin")
            dest_id = payload.get("destination")
            criteria = payload.get("criteria", "time").lower()

            if not origin_id or not dest_id:
                self._send_json(400, {"error": "Origin and destination are required"})
                return

            if origin_id not in network_instance.stops or dest_id not in network_instance.stops:
                self._send_json(404, {"error": "Selected stop ID not found in network"})
                return

            if origin_id == dest_id:
                self._send_json(400, {"error": "Origin and Destination must be distinct"})
                return

            journey = network_instance.find_optimal_route(origin_id, dest_id, weight_type=criteria)
            if not journey:
                self._send_json(404, {"error": f"No transit route found between {origin_id} and {dest_id}"})
                return

            sdg_data = SDGImpactEvaluator.get_sdg_impact_data(journey, available_vehicles)

            self._send_json(200, {
                "journey": journey.to_dict(),
                "sdg_impact": sdg_data
            })
            return

        elif path == "/api/compare":
            # Multi-criteria simultaneous route solver (time, fare, distance, co2)
            origin_id = payload.get("origin")
            dest_id = payload.get("destination")

            if not origin_id or not dest_id:
                self._send_json(400, {"error": "Origin and destination are required"})
                return

            if origin_id not in network_instance.stops or dest_id not in network_instance.stops:
                self._send_json(404, {"error": "Stop ID not found in network"})
                return

            criteria_list = ["time", "fare", "distance", "co2"]
            results = {}
            for crit in criteria_list:
                j = network_instance.find_optimal_route(origin_id, dest_id, weight_type=crit)
                if j:
                    results[crit] = {
                        "journey": j.to_dict(),
                        "sdg_impact": SDGImpactEvaluator.get_sdg_impact_data(j, available_vehicles)
                    }
                else:
                    results[crit] = None

            self._send_json(200, {
                "origin": {"id": origin_id, "name": network_instance.stops[origin_id].name},
                "destination": {"id": dest_id, "name": network_instance.stops[dest_id].name},
                "comparisons": results
            })
            return

        elif path == "/api/stops":
            # Add a new stop
            stop_id = payload.get("id", "").strip()
            name = payload.get("name", "").strip()
            x = payload.get("x")
            y = payload.get("y")

            if not stop_id or not name:
                self._send_json(400, {"error": "Stop ID and Name are required"})
                return

            if stop_id in network_instance.stops:
                self._send_json(400, {"error": f"Stop '{stop_id}' already exists"})
                return

            network_instance.add_stop(stop_id, name)
            if x is not None and y is not None:
                DEFAULT_COORDINATES[stop_id] = {"x": float(x), "y": float(y)}
            else:
                DEFAULT_COORDINATES[stop_id] = {"x": 300, "y": 300}

            self._send_json(201, {
                "message": f"Stop {name} [{stop_id}] added successfully",
                "network": get_network_payload()
            })
            return

        elif path == "/api/connections":
            # Add a new route segment
            from_id = payload.get("from_id")
            to_id = payload.get("to_id")
            distance_km = float(payload.get("distance_km", 0.0))
            vehicle_id = payload.get("vehicle_id")
            bidirectional = bool(payload.get("bidirectional", True))

            if not from_id or not to_id or distance_km <= 0 or not vehicle_id:
                self._send_json(400, {"error": "Missing or invalid connection parameters"})
                return

            if from_id not in network_instance.stops or to_id not in network_instance.stops:
                self._send_json(404, {"error": "Origin or destination stop not in network"})
                return

            veh_match = next((v for v in available_vehicles if v.vehicle_id == vehicle_id), None)
            if not veh_match:
                self._send_json(404, {"error": f"Vehicle ID '{vehicle_id}' not found"})
                return

            network_instance.add_connection(from_id, to_id, distance_km, veh_match, bidirectional=bidirectional)

            self._send_json(201, {
                "message": "Connection established successfully",
                "network": get_network_payload()
            })
            return
        elif path == "/api/stops/delete":
            stop_id = payload.get("id")
            if not stop_id:
                self._send_json(400, {"error": "Stop ID is required"})
                return
            if stop_id not in network_instance.stops:
                self._send_json(404, {"error": f"Stop '{stop_id}' not found"})
                return
            stop_name = network_instance.stops[stop_id].name
            network_instance.remove_stop(stop_id)
            if stop_id in DEFAULT_COORDINATES:
                del DEFAULT_COORDINATES[stop_id]
            self._send_json(200, {
                "message": f"Stop '{stop_name}' [{stop_id}] and its transit links were deleted",
                "network": get_network_payload()
            })
            return

        elif path == "/api/connections/delete":
            from_id = payload.get("from_id")
            to_id = payload.get("to_id")
            vehicle_id = payload.get("vehicle_id")
            bidirectional = bool(payload.get("bidirectional", True))

            if not from_id or not to_id:
                self._send_json(400, {"error": "Origin and destination are required"})
                return

            removed = network_instance.remove_connection(from_id, to_id, vehicle_id, bidirectional=bidirectional)
            if removed:
                self._send_json(200, {
                    "message": "Connection removed successfully",
                    "network": get_network_payload()
                })
            else:
                self._send_json(404, {"error": "Connection not found between specified stops"})
            return

        elif path == "/api/stops/update_coords":
            coords_list = payload.get("coords", [])
            # Support single stop {id, x, y} or list of {id, x, y}
            if "id" in payload:
                coords_list = [payload]
            for item in coords_list:
                sid = item.get("id")
                if sid:
                    DEFAULT_COORDINATES[sid] = {
                        "x": float(item.get("x", 200)),
                        "y": float(item.get("y", 200))
                    }
            self._send_json(200, {"message": "Coordinates updated successfully"})
            return

        elif path == "/api/reset":
            # Reset network to initial prototype configuration
            network_instance, available_vehicles = build_sample_network()
            DEFAULT_COORDINATES.clear()
            DEFAULT_COORDINATES.update({
                "S1": {"x": 160, "y": 280},
                "S2": {"x": 420, "y": 140},
                "S3": {"x": 300, "y": 420},
                "S4": {"x": 520, "y": 460},
                "S5": {"x": 680, "y": 300},
                "S6": {"x": 860, "y": 160},
            })
            self._send_json(200, {
                "message": "Network reset to default topology",
                "network": get_network_payload()
            })
            return

        else:
            self._send_json(404, {"error": f"Endpoint '{path}' not found"})


def find_free_port(starting_port=5000):
    import socket
    port = starting_port
    while port < starting_port + 100:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(('127.0.0.1', port)) != 0:
                return port
        port += 1
    return starting_port


def run_server(port=None):
    if port is None:
        port = find_free_port(5000)

    server_address = ('0.0.0.0', port)
    httpd = ThreadingHTTPServer(server_address, TransportApiHandler)
    print(f"\n=================================================================")
    print(f" SMART PUBLIC TRANSPORT WEB DASHBOARD IS RUNNING")
    print(f" URL: http://localhost:{port}")
    print(f" Serving UI from: {STATIC_DIR}")
    print(f" Press Ctrl+C to stop.")
    print(f"=================================================================\n")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server gracefully...")
        httpd.shutdown()


if __name__ == "__main__":
    port_arg = int(os.environ.get("PORT", sys.argv[1] if len(sys.argv) > 1 else 5000))
    run_server(port_arg)
