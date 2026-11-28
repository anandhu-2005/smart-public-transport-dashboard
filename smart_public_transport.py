import heapq


# ---------- OOP CLASSES ----------

class Stop:
    """Represents a public transport stop."""
    def __init__(self, name):
        self.name = name


class Vehicle:
    """Represents a vehicle and its assumed emission factor."""
    def __init__(self, vehicle_type, emission_factor):
        self.vehicle_type = vehicle_type
        self.emission_factor = emission_factor  # kg CO2 / passenger-km

    def calculate_emission(self, distance, passengers):
        return distance * self.emission_factor * passengers


class TransportRoute:
    """Represents a connection between two transport stops."""
    def __init__(self, source, destination, distance, time, fare):
        self.source = source
        self.destination = destination
        self.distance = distance
        self.time = time
        self.fare = fare


class Journey:
    """Stores journey information."""
    def __init__(self, source, destination, passengers):
        self.source = source
        self.destination = destination
        self.passengers = passengers


class TransportSystem:
    """Stores the transport network and performs Dijkstra's algorithm."""

    def __init__(self):
        self.stops = {}
        self.routes = []
        self.graph = {}

    def add_stop(self, stop):
        self.stops[stop.name] = stop
        self.graph.setdefault(stop.name, [])

    def add_route(self, route):
        self.routes.append(route)

        # Bidirectional connection
        self.graph[route.source.name].append(route)

        reverse_route = TransportRoute(
            route.destination,
            route.source,
            route.distance,
            route.time,
            route.fare
        )

        self.graph[route.destination.name].append(reverse_route)

    def dijkstra(self, source, destination, criterion):
        """Find shortest, fastest, or cheapest route."""

        heap = [(0, source, [source])]

        best_cost = {
            stop: float("inf")
            for stop in self.graph
        }

        best_cost[source] = 0

        while heap:
            cost, current, path = heapq.heappop(heap)

            if cost > best_cost[current]:
                continue

            if current == destination:
                return path, cost

            for route in self.graph[current]:

                if criterion == "distance":
                    weight = route.distance

                elif criterion == "time":
                    weight = route.time

                elif criterion == "fare":
                    weight = route.fare

                new_cost = cost + weight

                if new_cost < best_cost[route.destination.name]:

                    best_cost[route.destination.name] = new_cost

                    heapq.heappush(
                        heap,
                        (
                            new_cost,
                            route.destination.name,
                            path + [route.destination.name]
                        )
                    )

        return None, None

    def get_route_details(self, path):

        total_distance = 0
        total_time = 0
        total_fare = 0

        for i in range(len(path) - 1):

            current = path[i]
            next_stop = path[i + 1]

            for route in self.graph[current]:

                if route.destination.name == next_stop:

                    total_distance += route.distance
                    total_time += route.time
                    total_fare += route.fare

                    break

        return total_distance, total_time, total_fare

    def show_vehicle_analysis(self, distance, passengers):

        vehicles = [
            Vehicle("Electric Bus", 0.020),
            Vehicle("Hybrid Bus", 0.025),
            Vehicle("Diesel Bus", 0.035)
        ]

        print("\n----------- VEHICLE & CO2 ANALYSIS -----------")

        print(f"Distance: {distance:.0f} km")
        print(f"Passengers: {passengers}")

        print("\nVehicle              Estimated CO2")
        print("-----------------------------------")

        for vehicle in vehicles:

            emission = vehicle.calculate_emission(
                distance,
                passengers
            )

            print(
                f"{vehicle.vehicle_type:<20} "
                f"{emission:.2f} kg"
            )

        print("\nNote: Emission factors are assumed illustrative")
        print("values used only for prototype demonstration.")


# ---------- CREATE TRANSPORT SYSTEM ----------

def create_system():

    system = TransportSystem()

    stop_names = [
        "Perumbavoor",
        "Aluva",
        "Angamaly",
        "Edappally",
        "Kakkanad"
    ]

    for name in stop_names:
        system.add_stop(Stop(name))

    # Sample prototype data
    routes = [

        ("Perumbavoor", "Aluva", 25, 45, 40),

        ("Aluva", "Kakkanad", 15, 30, 30),

        ("Perumbavoor", "Angamaly", 18, 25, 30),

        ("Angamaly", "Kakkanad", 24, 40, 50),

        ("Aluva", "Edappally", 12, 20, 25),

        ("Edappally", "Kakkanad", 10, 25, 20)
    ]

    for source, destination, distance, time, fare in routes:

        route = TransportRoute(
            system.stops[source],
            system.stops[destination],
            distance,
            time,
            fare
        )

        system.add_route(route)

    return system


# ---------- USER INPUT FUNCTIONS ----------

def display_stops(system):

    print("\nAvailable Stops:")

    for stop in system.stops:
        print(f"- {stop}")


def get_stop(system, message):

    while True:

        value = input(message).strip()

        for stop_name in system.stops:

            if value.lower() == stop_name.lower():
                return stop_name

        print("Invalid stop. Please choose a stop from the list.")


def get_passengers():

    while True:

        try:

            passengers = int(
                input("Number of passengers: ")
            )

            if passengers > 0:
                return passengers

            print("Enter a positive number.")

        except ValueError:

            print("Enter a valid whole number.")


# ---------- MAIN PROGRAM ----------
def main():

    system = create_system()

    print("=" * 55)
    print(" SMART PUBLIC TRANSPORT AND ROUTE OPTIMIZATION")
    print("=" * 55)

    display_stops(system)

    # ---------------- INITIAL JOURNEY ----------------

    source = get_stop(
        system,
        "\nEnter source: "
    )

    destination = get_stop(
        system,
        "Enter destination: "
    )

    while destination == source:

        print("Source and destination cannot be the same.")

        destination = get_stop(
            system,
            "Enter destination: "
        )

    passengers = get_passengers()

    # ==================================================
    # MAIN MENU LOOP
    # ==================================================

    while True:

        print("\n")
        print("=" * 55)
        print(f" CURRENT JOURNEY: {source} -> {destination}")
        print("=" * 55)

        print("\nChoose an option:")
        print("1. Shortest Route")
        print("2. Fastest Route")
        print("3. Cheapest Route")
        print("4. Change Route")
        print("5. Exit")

        choice = input("\nEnter choice (1-5): ").strip()

        # ==================================================
        # EXIT
        # ==================================================

        if choice == "5":

            print("\nThank you for using the")
            print("Smart Public Transport System!")

            print("\nProgram exited successfully.")

            break

        # ==================================================
        # CHANGE ROUTE
        # ==================================================

        if choice == "4":

            print("\n")
            print("=" * 55)
            print(" CHANGE JOURNEY")
            print("=" * 55)

            source = get_stop(
                system,
                "\nEnter new source: "
            )

            destination = get_stop(
                system,
                "Enter new destination: "
            )

            while destination == source:

                print(
                    "Source and destination "
                    "cannot be the same."
                )

                destination = get_stop(
                    system,
                    "Enter new destination: "
                )

            passengers = get_passengers()

            print("\nJourney changed successfully.")

            # Go back to menu
            continue

        # ==================================================
        # INVALID OPTION
        # ==================================================

        if choice not in ("1", "2", "3"):

            print(
                "\nInvalid choice."
                "\nPlease select 1, 2, 3, 4 or 5."
            )

            continue

        # ==================================================
        # SELECT ROUTE CRITERION
        # ==================================================

        if choice == "1":

            criterion = "distance"
            title = "SHORTEST ROUTE"

        elif choice == "2":

            criterion = "time"
            title = "FASTEST ROUTE"

        else:

            criterion = "fare"
            title = "CHEAPEST ROUTE"

        # ==================================================
        # RUN DIJKSTRA
        # ==================================================

        path, cost = system.dijkstra(
            source,
            destination,
            criterion
        )

        if path is None:

            print("\nNo route is available.")

            continue

        # ==================================================
        # CALCULATE ROUTE DETAILS
        # ==================================================

        distance, time, fare = system.get_route_details(path)

        # ==================================================
        # DISPLAY SELECTED ROUTE
        # ==================================================

        print("\n")
        print("-" * 55)
        print(f" {title}")
        print("-" * 55)

        print("\nRoute:")
        print(" -> ".join(path))

        print(
            f"\nDistance : {distance:.0f} km"
        )

        print(
            f"Time     : {time:.0f} minutes"
        )

        print(
            f"Fare     : Rs. {fare:.0f}"
        )

        # ==================================================
        # CO2 ANALYSIS
        # ==================================================

        system.show_vehicle_analysis(
            distance,
            passengers
        )

        # ==================================================
        # RESULT FINISHED
        # NOW RETURN TO MENU
        # ==================================================

        print("\n")
        print("-" * 55)
        print("Route result displayed successfully.")
        print("-" * 55)

        input("\nPress ENTER to return to the menu...")

        # After ENTER, the while loop starts again
        # and displays the options.


if __name__ == "__main__":
    main()