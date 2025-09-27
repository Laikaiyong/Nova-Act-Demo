"""
Amazon Nova Act Demo: Airbnb Hostel Search with Filters
This demo shows how to use Nova Act to search for hostels on Airbnb,
apply various filters, use dropdowns, and compare options.
"""

from nova_act import NovaAct
from typing import List
from datetime import datetime, timedelta

class AirbnbSearchDemo:
    def __init__(self):
        pass

    def search_hostels_workflow(self, location: str, checkin_date: str, checkout_date: str, guests: int = 1):
        """
        Complete hostel search workflow on Airbnb with advanced filtering
        """
        print(f"🏨 Searching for hostels in {location}")
        print(f"📅 Check-in: {checkin_date}, Check-out: {checkout_date}")
        print(f"👥 Guests: {guests}")

        with NovaAct(starting_page="https://www.airbnb.com") as nova:
            # Complete search and filtering workflow
            result = nova.act(f"""
                Search for budget hostels in {location} with the following criteria:

                1. Initial Search Setup:
                   - Wait for Airbnb homepage to load
                   - Click on the location search box and enter '{location}'
                   - Set check-in date to {checkin_date} using the date picker
                   - Set check-out date to {checkout_date} using the date picker
                   - Set number of guests to {guests} using the guests dropdown
                   - Click the search button

                2. Apply Hostel-Specific Filters:
                   - Set price range to RM 1000 - RM 3000 per night
                   - In Amenities section, select:
                     * WiFi
                   - Click 'Show results' to apply filters

                3. Sort and Analyze Results:
                   - Review the first 5 results
                   - For each result, note:
                     * Price per night
                     * Rating and number of reviews
                     * Room type
                     * Key amenities
                     * Google Map Link

                Return a summary of the best 5 hostel options with their key details.
            """)

        return result

def run_airbnb_demos():
    """
    Run various Airbnb hostel search demonstrations
    """
    demo = AirbnbSearchDemo()

    print("🚀 Amazon Nova Act Airbnb Hostel Search Demos")
    print("=" * 60)

    results = {}

    # Demo 1: Basic hostel search with filters
    checkin = (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d")
    checkout = (datetime.now() + timedelta(days=35)).strftime("%Y-%m-%d")

    print("\n🏨 Demo 1: Basic Hostel Search")
    results['basic_search'] = demo.search_hostels_workflow(
        location="Amsterdam, Netherlands",
        checkin_date=checkin,
        checkout_date=checkout,
        guests=1
    )

    print("\n✅ All Airbnb demos completed!")
    return results
if __name__ == "__main__":
    run_airbnb_demos()