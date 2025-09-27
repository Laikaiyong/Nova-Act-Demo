"""
Amazon Nova Act Demo: Trip Planning with Google Maps
This demo shows how to use Nova Act to plan a trip by searching locations on Google Maps,
getting directions, and finding nearby points of interest.
"""
from nova_act import NovaAct

from typing import List

class TripPlannerDemo:
    def __init__(self):
        pass

    def plan_trip_workflow(self, origin: str, destination: str, trip_type: str = "tourist"):
        """
        Complete trip planning workflow using Google Maps
        """
        print(f"🗺️  Planning trip from {origin} to {destination}")

        with NovaAct(starting_page="https://maps.google.com") as nova:
            # Step 1: Search for origin and get directions
            print(f"\n1. Setting up route from {origin} to {destination}")
            result = nova.act(f"""
                1. Wait for Google Maps to load completely
                2. Click on the search box and type '{origin}' then press Enter
                3. Wait for the location to load, then click the 'Directions' button
                4. Enter '{destination}' as the destination and press Enter
                5. Wait for the route to be calculated and displayed
            """)

            # Step 2: Analyze route options
            print("\n2. Analyzing route options...")
            result = nova.act("""
                Look at the available route options shown on the left side.
                If multiple routes are available, compare them based on:
                - Travel time
                - Distance
                - Traffic conditions
                Select the most optimal route by clicking on it.
                Return the selected route details including time and distance.
            """)

            # Step 3: Find points of interest along the route
            print("\n3. Finding points of interest...")
            if trip_type == "tourist":
                search_terms = ["restaurants", "tourist attractions", "hotels", "gas stations"]
            elif trip_type == "business":
                search_terms = ["hotels", "restaurants", "parking garages"]
            else:
                search_terms = ["restaurants", "gas stations", "rest stops"]

            poi_results = []
            for poi in search_terms:
                print(f"   Searching for {poi} along route...")
                result = nova.act(f"""
                    Search for '{poi}' along the current route by:
                    1. Using the search box to type '{poi} along route' or '{poi} near route'
                    2. Look at the results that appear as pins on the map
                    3. Click on 4 or 5 stars rated options to see details
                    4. Return the names, ratings, and brief descriptions of the best options
                """)
                poi_results.append(result)

            # Step 4: Save or share the route
            print("\n4. Getting shareable route link...")
            result = nova.act("""
                Create a shareable link for this route by:
                1. Looking for a 'Share' button or menu option
                2. If found, click it to get a shareable URL
                3. If no share button, try right-clicking on the route for options
                4. Return the shareable URL or explain how to save this route
            """)

        print("\n✅ Trip planning complete!")
        return {
            'route_details': result,
            'points_of_interest': poi_results
        }

def run_trip_planning_demos():
    """
    Run various trip planning demonstrations
    """
    demo = TripPlannerDemo()

    print("🚀 Amazon Nova Act Trip Planning Demos")
    print("=" * 50)

    results = {}

    # Demo 1: Simple trip planning
    print("\n🗺️  Demo 1: Simple Trip Planning")
    results['simple_trip'] = demo.plan_trip_workflow(
        origin="Sunway University Subang",
        destination="Merdeka Square",
        trip_type="tourist"
    )

if __name__ == "__main__":
    run_trip_planning_demos()