"""
Smart Public Transport and Route Optimization System
=====================================================
A prototype designed to identify and recommend optimal public transport routes
between stops using Dijkstra's shortest-path algorithm.

Key Features:
- Object-Oriented Programming (OOP) representation:
    - Stop (Transport stops)
    - Route / RouteSegment (Connections between stops)
    - Vehicle (Buses, Metro/Trains, Electric Buses, Auto/Cabs with emission factors)
    - Journey (Computed itinerary, costs, and carbon footprint)
    - TransportNetwork (Graph representation & Dijkstra's Algorithm)
- Optimization Criteria: Distance (km), Travel Time (mins), or Fare (Rs / $)
- Environmental Impact & Sustainability:
    - Calculates estimated CO2 emissions for each vehicle type along the route.
    - Comparison between private cars and public transport modes.
- SDG Mapping:
    - SDG 11: Sustainable Cities and Communities
    - SDG 13: Climate Action
"""

import heapq
from typing import Dict, List, Tuple, Optional


class Stop:
    """Represents a public transport stop or transit station."""
    def __init__(self, stop_id: str, name: str):
        self.stop_id = stop_id
        self.name = name

    def __repr__(self):
        return f"Stop({self.stop_id}, '{self.name}')"


class Vehicle:
    """
    Represents a transit vehicle type and its emission profile.
    
    emission_factor: Average CO2 emissions in grams per passenger-km (g CO2/p-km).
    base_fare_rate: Monetary cost per kilometer.
    avg_speed_kmh: Average speed in km/h.
    """
    def __init__(self, vehicle_id: str, name: str, vehicle_type: str, 
                 emission_factor: float, base_fare_rate: float, avg_speed_kmh: float):
        self.vehicle_id = vehicle_id
        self.name = name
        self.vehicle_type = vehicle_type
        self.emission_factor = emission_factor  # g CO2 per passenger-km
        self.base_fare_rate = base_fare_rate    # Cost per km
        self.avg_speed_kmh = avg_speed_kmh

    def calculate_travel_time(self, distance_km: float) -> float:
        """Returns estimated time in minutes."""
        return (distance_km / self.avg_speed_kmh) * 60.0

    def calculate_fare(self, distance_km: float) -> float:
        """Returns estimated fare with minimum base cost."""
        return max(10.0, distance_km * self.base_fare_rate)

    def calculate_emissions(self, distance_km: float) -> float:
        """Returns total CO2 emissions in grams."""
        return distance_km * self.emission_factor

    def __repr__(self):
        return f"Vehicle({self.name}, Type: {self.vehicle_type})"


class RouteSegment:
    """Represents a directed link/edge between two stops."""
    def __init__(self, origin: Stop, destination: Stop, distance_km: float, vehicle: Vehicle):
        self.origin = origin
        self.destination = destination
        self.distance_km = distance_km
        self.vehicle = vehicle

    @property
    def travel_time_mins(self) -> float:
        return self.vehicle.calculate_travel_time(self.distance_km)

    @property
    def fare(self) -> float:
        return self.vehicle.calculate_fare(self.distance_km)

    @property
    def emissions_g(self) -> float:
        return self.vehicle.calculate_emissions(self.distance_km)


class Journey:
    """Represents an optimal journey result containing segments and cumulative metrics."""
    def __init__(self, segments: List[RouteSegment], criteria: str):
        self.segments = segments
        self.criteria = criteria
        self.total_distance_km = sum(s.distance_km for s in segments)
        self.total_time_mins = sum(s.travel_time_mins for s in segments)
        self.total_fare = sum(s.fare for s in segments)
        self.total_co2_grams = sum(s.emissions_g for s in segments)

    def print_itinerary(self):
        print("\n" + "=" * 65)
        print(f" JOURNEY ITINERARY (Optimized by: {self.criteria.upper()})")
        print("=" * 65)
        if not self.segments:
            print("No segments found for this journey.")
            return

        for idx, seg in enumerate(self.segments, 1):
            print(f" Step {idx}: {seg.origin.name} -> {seg.destination.name}")
            print(f"   Mode: {seg.vehicle.name} ({seg.vehicle.vehicle_type})")
            print(f"   Distance: {seg.distance_km:.2f} km | Time: {seg.travel_time_mins:.1f} mins | Fare: Rs {seg.fare:.2f}")
            print(f"   CO2 Emissions: {seg.emissions_g:.1f} g")

        print("-" * 65)
        print(f" TOTAL DISTANCE : {self.total_distance_km:.2f} km")
        print(f" TOTAL TIME     : {self.total_time_mins:.1f} mins")
        print(f" TOTAL FARE     : Rs {self.total_fare:.2f}")
        print(f" TOTAL CO2      : {self.total_co2_grams:.1f} g ({self.total_co2_grams / 1000.0:.3f} kg)")
        print("=" * 65)

    def to_dict(self) -> dict:
        return {
            "criteria": self.criteria,
            "total_distance_km": round(self.total_distance_km, 2),
            "total_time_mins": round(self.total_time_mins, 1),
            "total_fare": round(self.total_fare, 2),
            "total_co2_grams": round(self.total_co2_grams, 1),
            "total_co2_kg": round(self.total_co2_grams / 1000.0, 3),
            "segment_count": len(self.segments),
            "segments": [
                {
                    "origin_id": s.origin.stop_id,
                    "origin_name": s.origin.name,
                    "destination_id": s.destination.stop_id,
                    "destination_name": s.destination.name,
                    "distance_km": round(s.distance_km, 2),
                    "travel_time_mins": round(s.travel_time_mins, 1),
                    "fare": round(s.fare, 2),
                    "emissions_g": round(s.emissions_g, 1),
                    "vehicle": {
                        "id": s.vehicle.vehicle_id,
                        "name": s.vehicle.name,
                        "type": s.vehicle.vehicle_type,
                        "emission_factor": s.vehicle.emission_factor,
                        "base_fare_rate": s.vehicle.base_fare_rate,
                        "avg_speed_kmh": s.vehicle.avg_speed_kmh
                    }
                }
                for s in self.segments
            ]
        }


class TransportNetwork:
    """Graph representation of stops and transit route connections."""
    def __init__(self):
        self.stops: Dict[str, Stop] = {}
        self.adjacency: Dict[str, List[RouteSegment]] = {}

    def add_stop(self, stop_id: str, name: str) -> Stop:
        stop = Stop(stop_id, name)
        self.stops[stop_id] = stop
        if stop_id not in self.adjacency:
            self.adjacency[stop_id] = []
        return stop

    def add_connection(self, from_id: str, to_id: str, distance_km: float, 
                       vehicle: Vehicle, bidirectional: bool = True):
        origin = self.stops[from_id]
        dest = self.stops[to_id]
        
        seg1 = RouteSegment(origin, dest, distance_km, vehicle)
        self.adjacency[from_id].append(seg1)
        
        if bidirectional:
            seg2 = RouteSegment(dest, origin, distance_km, vehicle)
            self.adjacency[to_id].append(seg2)

    def remove_stop(self, stop_id: str) -> bool:
        """Removes a stop and all associated incoming and outgoing connections."""
        if stop_id not in self.stops:
            return False
        if stop_id in self.adjacency:
            del self.adjacency[stop_id]
        for u in self.adjacency:
            self.adjacency[u] = [s for s in self.adjacency[u] if s.destination.stop_id != stop_id]
        del self.stops[stop_id]
        return True

    def remove_connection(self, from_id: str, to_id: str, vehicle_id: Optional[str] = None, bidirectional: bool = True) -> bool:
        """Removes route connection(s) between two stops."""
        removed = False
        if from_id in self.adjacency:
            orig_len = len(self.adjacency[from_id])
            self.adjacency[from_id] = [
                s for s in self.adjacency[from_id]
                if not (s.destination.stop_id == to_id and (vehicle_id is None or s.vehicle.vehicle_id == vehicle_id))
            ]
            if len(self.adjacency[from_id]) < orig_len:
                removed = True

        if bidirectional and to_id in self.adjacency:
            self.adjacency[to_id] = [
                s for s in self.adjacency[to_id]
                if not (s.destination.stop_id == from_id and (vehicle_id is None or s.vehicle.vehicle_id == vehicle_id))
            ]
        return removed

    def find_optimal_route(self, start_id: str, target_id: str, 
                           weight_type: str = "distance") -> Optional[Journey]:
        """
        Dijkstra's Shortest Path Algorithm
        
        weight_type options:
        - 'distance': Minimizes total kilometers traveled
        - 'time': Minimizes travel duration in minutes
        - 'fare': Minimizes passenger cost
        """
        if start_id not in self.stops or target_id not in self.stops:
            return None

        # Priority queue stores: (accumulated_cost, current_stop_id)
        pq: List[Tuple[float, str]] = [(0.0, start_id)]
        costs: Dict[str, float] = {stop_id: float('inf') for stop_id in self.stops}
        costs[start_id] = 0.0
        
        # Parent pointer to reconstruct segments: {node: (previous_node, RouteSegment)}
        parent: Dict[str, Optional[Tuple[str, RouteSegment]]] = {start_id: None}

        while pq:
            current_cost, u = heapq.heappop(pq)

            if current_cost > costs[u]:
                continue

            if u == target_id:
                break

            for segment in self.adjacency.get(u, []):
                v = segment.destination.stop_id
                
                if weight_type == "time":
                    edge_weight = segment.travel_time_mins
                elif weight_type == "fare":
                    edge_weight = segment.fare
                elif weight_type in ("co2", "emissions"):
                    edge_weight = segment.emissions_g
                else:  # default is distance
                    edge_weight = segment.distance_km

                new_cost = current_cost + edge_weight
                if new_cost < costs[v]:
                    costs[v] = new_cost
                    parent[v] = (u, segment)
                    heapq.heappush(pq, (new_cost, v))

        if costs[target_id] == float('inf'):
            return None

        # Reconstruct path from destination to origin
        path_segments: List[RouteSegment] = []
        curr = target_id
        while parent[curr] is not None:
            prev_node, seg = parent[curr]
            path_segments.append(seg)
            curr = prev_node

        path_segments.reverse()
        return Journey(path_segments, criteria=weight_type)

    def to_dict(self) -> dict:
        """Returns JSON-serializable representation of network."""
        stops_data = [{"id": s.stop_id, "name": s.name} for s in self.stops.values()]
        connections_data = []
        seen = set()
        for from_id, segs in self.adjacency.items():
            for s in segs:
                to_id = s.destination.stop_id
                pair_key = tuple(sorted([from_id, to_id])) + (s.vehicle.vehicle_id,)
                if pair_key in seen:
                    continue
                seen.add(pair_key)
                connections_data.append({
                    "from_id": from_id,
                    "to_id": to_id,
                    "from_name": s.origin.name,
                    "to_name": s.destination.name,
                    "distance_km": s.distance_km,
                    "travel_time_mins": s.travel_time_mins,
                    "fare": s.fare,
                    "emissions_g": s.emissions_g,
                    "vehicle": {
                        "id": s.vehicle.vehicle_id,
                        "name": s.vehicle.name,
                        "type": s.vehicle.vehicle_type,
                        "emission_factor": s.vehicle.emission_factor,
                        "base_fare_rate": s.vehicle.base_fare_rate,
                        "avg_speed_kmh": s.vehicle.avg_speed_kmh
                    }
                })
        return {
            "stops": stops_data,
            "connections": connections_data
        }


class SDGImpactEvaluator:
    """
    Evaluates and reports alignment with UN Sustainable Development Goals (SDGs):
    - SDG 11: Sustainable Cities and Communities
    - SDG 13: Climate Action
    """
    # Baseline comparison: Average private combustion car emissions ~160 g CO2 / km
    CAR_EMISSION_FACTOR = 160.0  # g CO2 / km

    @classmethod
    def evaluate_sdg_impact(cls, journey: Journey, alternative_vehicles: List[Vehicle]):
        print("\n" + "#" * 65)
        print(" SUSTAINABLE DEVELOPMENT GOALS (SDG) IMPACT REPORT")
        print("#" * 65)

        # Baseline Private Car comparison
        car_emissions = journey.total_distance_km * cls.CAR_EMISSION_FACTOR
        saved_co2 = car_emissions - journey.total_co2_grams
        saving_pct = (saved_co2 / car_emissions * 100.0) if car_emissions > 0 else 0.0

        print("\n[SDG 11 - Sustainable Cities and Communities]")
        print("  * Target 11.2: Provide access to safe, affordable, accessible, and")
        print("    sustainable transport systems for all, improving road safety.")
        print(f"  * Optimization Criteria Used  : {journey.criteria.capitalize()} Optimization")
        print(f"  * Urban Congestion Relief     : Replaces solo private vehicle trips across {len(journey.segments)} transit segment(s).")
        print(f"  * Economic Accessibility      : Total Transit Fare = Rs {journey.total_fare:.2f}")

        print("\n[SDG 13 - Climate Action]")
        print("  * Target 13.2: Integrate climate change measures into policies and planning.")
        print(f"  * Baseline (Private Car) CO2  : {car_emissions:.1f} g ({car_emissions/1000:.3f} kg)")
        print(f"  * Optimized Route CO2         : {journey.total_co2_grams:.1f} g ({journey.total_co2_grams/1000:.3f} kg)")
        print(f"  * Total CO2 Saved             : {saved_co2:.1f} g ({saving_pct:.1f}% reduction)")

        print("\n[Comparative Carbon Footprint for Complete Journey by Mode]:")
        for veh in alternative_vehicles:
            est_co2 = veh.calculate_emissions(journey.total_distance_km)
            diff = car_emissions - est_co2
            status = "Best Eco-Choice" if veh.emission_factor == min(v.emission_factor for v in alternative_vehicles) else "Standard"
            print(f"  - {veh.name:<20} : {est_co2:6.1f} g CO2 ({diff:+6.1f} g vs Car) [{status}]")
        print("#" * 65 + "\n")

    @classmethod
    def get_sdg_impact_data(cls, journey: Journey, alternative_vehicles: List[Vehicle]) -> dict:
        car_emissions = journey.total_distance_km * cls.CAR_EMISSION_FACTOR
        saved_co2 = max(0.0, car_emissions - journey.total_co2_grams)
        saving_pct = (saved_co2 / car_emissions * 100.0) if car_emissions > 0 else 0.0

        mode_comparisons = []
        min_factor = min(v.emission_factor for v in alternative_vehicles) if alternative_vehicles else 0
        for veh in alternative_vehicles:
            est_co2 = veh.calculate_emissions(journey.total_distance_km)
            diff = car_emissions - est_co2
            mode_comparisons.append({
                "vehicle_id": veh.vehicle_id,
                "name": veh.name,
                "type": veh.vehicle_type,
                "emissions_g": round(est_co2, 1),
                "emissions_kg": round(est_co2 / 1000.0, 3),
                "diff_vs_car_g": round(diff, 1),
                "is_best_eco": (veh.emission_factor == min_factor)
            })

        # Equivalent environmental benefits (fun tangible metrics)
        trees_absorbed_days = round(saved_co2 / 59.0, 1)  # ~59g CO2 absorbed per day per mature tree
        smartphones_charged = int(saved_co2 / 8.22)       # ~8.22g CO2 per smartphone charge

        return {
            "car_emissions_g": round(car_emissions, 1),
            "car_emissions_kg": round(car_emissions / 1000.0, 3),
            "journey_emissions_g": round(journey.total_co2_grams, 1),
            "journey_emissions_kg": round(journey.total_co2_grams / 1000.0, 3),
            "saved_co2_g": round(saved_co2, 1),
            "saved_co2_kg": round(saved_co2 / 1000.0, 3),
            "saving_pct": round(saving_pct, 1),
            "tangible_metrics": {
                "trees_absorbed_days": trees_absorbed_days,
                "smartphones_charged": smartphones_charged
            },
            "sdg_11": {
                "title": "Sustainable Cities and Communities (Target 11.2)",
                "description": "Safe, affordable, accessible, and sustainable urban transport systems for all.",
                "urban_congestion_relief_segments": len(journey.segments),
                "total_fare": round(journey.total_fare, 2),
                "affordability_score": "High" if journey.total_fare < 100 else "Moderate"
            },
            "sdg_13": {
                "title": "Climate Action (Target 13.2)",
                "description": "Integrate climate change measures and decarbonization into mobility planning.",
                "co2_reduction_rate": f"{saving_pct:.1f}%",
                "co2_saved_kg": round(saved_co2 / 1000.0, 3)
            },
            "mode_comparisons": mode_comparisons
        }


def build_sample_network():
    network = TransportNetwork()

    # 1. Transport Stops
    stops = {
        "S1": "Central Station",
        "S2": "Tech Park",
        "S3": "City Hospital",
        "S4": "University Campus",
        "S5": "Greenfield Suburb",
        "S6": "Airport Terminal"
    }
    for sid, name in stops.items():
        network.add_stop(sid, name)

    # 2. Vehicles with emission factors (g CO2/passenger-km), fare rate, speed (km/h)
    v_metro = Vehicle("V1", "Metro Rail", "Electric Rail", emission_factor=28.0, base_fare_rate=3.0, avg_speed_kmh=50.0)
    v_ebus = Vehicle("V2", "Electric City Bus", "EV Bus", emission_factor=22.0, base_fare_rate=2.5, avg_speed_kmh=30.0)
    v_dbus = Vehicle("V3", "Standard Diesel Bus", "Combustion Bus", emission_factor=85.0, base_fare_rate=2.0, avg_speed_kmh=25.0)
    v_auto = Vehicle("V4", "Auto-Rickshaw / Cab", "Light Motor", emission_factor=115.0, base_fare_rate=8.0, avg_speed_kmh=35.0)

    # 3. Network Connections (Origin, Destination, Distance, Mode)
    network.add_connection("S1", "S2", distance_km=8.0, vehicle=v_metro)
    network.add_connection("S1", "S3", distance_km=4.0, vehicle=v_ebus)
    network.add_connection("S2", "S6", distance_km=15.0, vehicle=v_metro)
    network.add_connection("S3", "S4", distance_km=5.0, vehicle=v_dbus)
    network.add_connection("S4", "S5", distance_km=6.0, vehicle=v_ebus)
    network.add_connection("S2", "S5", distance_km=7.0, vehicle=v_auto)
    network.add_connection("S5", "S6", distance_km=10.0, vehicle=v_ebus)

    available_modes = [v_metro, v_ebus, v_dbus, v_auto]
    return network, available_modes


def main():
    network, vehicles = build_sample_network()

    print("=" * 65)
    print(" SMART PUBLIC TRANSPORT & ROUTE OPTIMIZATION SYSTEM")
    print("=" * 65)
    print("Stops in Transit Network:")
    for sid, stop in network.stops.items():
        print(f"  [{sid}] {stop.name}")

    start_stop = "S1"   # Central Station
    dest_stop = "S6"    # Airport Terminal

    print(f"\nOrigin: [{start_stop}] {network.stops[start_stop].name}")
    print(f"Destination: [{dest_stop}] {network.stops[dest_stop].name}")

    # Optimize under different passenger criteria: Time, Fare, Distance
    for criterion in ["time", "fare", "distance"]:
        journey = network.find_optimal_route(start_stop, dest_stop, weight_type=criterion)
        if journey:
            journey.print_itinerary()
            if criterion == "time":
                # Evaluate and show the SDG mapping report
                SDGImpactEvaluator.evaluate_sdg_impact(journey, vehicles)


if __name__ == "__main__":
    main()