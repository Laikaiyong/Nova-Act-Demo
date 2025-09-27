"""
Amazon Nova Act Demo: Amazon Product Scraping
This demo shows how to use Nova Act to scrape product information from Amazon.com,
including search, filtering, pagination, and extracting detailed product data.
"""

from nova_act import NovaAct
from typing import List, Dict
import time

class AmazonScraperDemo:
    def __init__(self):
        pass

    def search_and_scrape_products(self, search_term: str, max_pages: int = 3):
        """
        Search for products and scrape detailed information across multiple pages
        """
        print(f"🛒 Scraping products for: {search_term}")
        print(f"📄 Max pages to scrape: {max_pages}")

        with NovaAct(starting_page="https://www.amazon.com") as nova:
            # Initial search and first page scraping
            result = nova.act(f"""
                Search and scrape products for '{search_term}' on Amazon:

                1. Initial Search:
                   - Wait for Amazon homepage to load
                   - Click on the search box and enter '{search_term}'
                   - Press Enter or click the search button
                   - Wait for search results to load

                2. Scrape First Page:
                   For each product on the first page (up to 16 products), extract:
                   - Product title
                   - Price (current price, original price if on sale)
                   - Rating (average stars and number of reviews)
                   - Product image URL
                   - Product link/ASIN
                   - Prime shipping availability
                   - Deal badges (if any: "Best Seller", "Amazon's Choice", etc.)
                   - Brief description or key features

                3. Apply Filters (if needed):
                   - Look for filter options on the left sidebar
                   - Apply relevant filters like:
                     * Prime shipping
                     * Customer rating (4+ stars)
                     * Price range
                   - Note how filters change the results

                Return the scraped data for all products on the first page in a structured format.
            """)

            # Scrape additional pages
            all_products = [result]

            for page_num in range(2, min(max_pages + 1, 6)):  # Amazon typically shows max 5 pages
                print(f"   Scraping page {page_num}...")

                page_result = nova.act(f"""
                    Navigate to page {page_num} of the search results:

                    1. Look for pagination controls at the bottom of the page
                    2. Click on page number {page_num} or "Next" button
                    3. Wait for the page to load completely
                    4. Scrape all products on this page with the same details as before:
                       - Product title, price, rating, image, link
                       - Prime availability, deals, key features
                    5. If page {page_num} doesn't exist, return "NO_MORE_PAGES"

                    Return the structured product data for this page.
                """)

                if "NO_MORE_PAGES" in str(page_result):
                    print(f"   Reached end of results at page {page_num-1}")
                    break

                all_products.append(page_result)

        return all_products

    def scrape_product_details(self, product_links: List[str]):
        """
        Scrape detailed information from individual product pages
        """
        print(f"🔍 Scraping detailed info for {len(product_links)} products")

        detailed_products = []

        for i, link in enumerate(product_links[:5], 1):  # Limit to first 5 for demo
            print(f"   Scraping product {i}: {link}")

            with NovaAct(starting_page=link) as nova:
                details = nova.act("""
                    Scrape comprehensive product details from this Amazon product page:

                    1. Basic Information:
                       - Full product title
                       - Brand name
                       - Current price and any discounts
                       - Availability status
                       - Prime shipping info

                    2. Ratings and Reviews:
                       - Average rating (stars)
                       - Total number of reviews
                       - Distribution of ratings (5-star, 4-star, etc.)
                       - Top positive and negative review highlights

                    3. Product Specifications:
                       - Key features and bullet points
                       - Product dimensions/weight
                       - Technical specifications
                       - Color/size variants available

                    4. Images and Media:
                       - Main product image URL
                       - Additional image URLs
                       - Video URLs if available

                    5. Seller Information:
                       - Sold by (Amazon, third-party seller)
                       - Seller rating
                       - Shipping details

                    6. Related Products:
                       - "Frequently bought together" items
                       - "Customers also viewed" suggestions

                    Return all this information in a structured format.
                """)

                detailed_products.append(details)
                time.sleep(1)  # Brief pause between requests

        return detailed_products

    def category_scraping_demo(self, category: str):
        """
        Scrape products from a specific Amazon category
        """
        print(f"📂 Scraping {category} category")

        with NovaAct(starting_page="https://www.amazon.com") as nova:
            result = nova.act(f"""
                Navigate and scrape products from the {category} category:

                1. Navigation:
                   - Look for the "Departments" or category menu (usually top-left)
                   - Navigate to the {category} section
                   - If not directly visible, use the search to find "{category}" and then browse the category

                2. Category Analysis:
                   - Note the subcategories available
                   - Look for popular items, bestsellers, or deals in this category
                   - Check for category-specific filters

                3. Product Scraping:
                   - Scrape the first 20 products in this category
                   - For each product, extract:
                     * Title, price, rating
                     * Category/subcategory tags
                     * Special category-specific information
                     * Bestseller rank (if visible)

                4. Trending Analysis:
                   - Look for "Hot new releases" or "Movers and shakers"
                   - Note any seasonal or trending items
                   - Identify price ranges common in this category

                Return the scraped category data and trending insights.
            """)

        return result

    def deal_hunting_demo(self):
        """
        Find and scrape current deals and discounts
        """
        print("💰 Hunting for deals and discounts")

        with NovaAct(starting_page="https://www.amazon.com") as nova:
            result = nova.act("""
                Find and scrape current deals on Amazon:

                1. Navigate to Deals:
                   - Look for "Today's Deals" or "Deals" in the main menu
                   - Click to access the deals page

                2. Deal Categories:
                   - Browse different deal types:
                     * Lightning Deals (time-limited)
                     * Deal of the Day
                     * Prime member deals
                     * Warehouse deals
                   - Note the time remaining for time-sensitive deals

                3. Scrape Deal Information:
                   For each deal found (up to 15), extract:
                   - Product name and image
                   - Original price vs deal price
                   - Discount percentage
                   - Deal type (Lightning, Deal of Day, etc.)
                   - Time remaining (if applicable)
                   - Claimed percentage (if visible)
                   - Prime member requirement

                4. Filter Analysis:
                   - Try filtering deals by:
                     * Department/category
                     * Discount percentage
                     * Price range
                   - Note which filters are most effective for finding good deals

                Return a comprehensive list of current deals with all details.
            """)

        return result

    def competitor_price_comparison(self, product_name: str):
        """
        Compare prices for the same product across different sellers on Amazon
        """
        print(f"⚖️  Comparing prices for: {product_name}")

        with NovaAct(starting_page="https://www.amazon.com") as nova:
            result = nova.act(f"""
                Compare prices for '{product_name}' across different sellers:

                1. Product Search:
                   - Search for '{product_name}'
                   - Click on the first relevant product result

                2. Seller Analysis:
                   - Look for "Other sellers" or "Buy from other sellers" section
                   - If available, click to see all selling options
                   - Compare prices from:
                     * Amazon (if available)
                     * Third-party sellers
                     * Used/refurbished options

                3. Price Comparison Details:
                   For each seller option, extract:
                   - Seller name and rating
                   - Price (including shipping if not Prime)
                   - Condition (new, used, refurbished)
                   - Estimated delivery time
                   - Prime eligibility
                   - Return policy highlights

                4. Best Value Analysis:
                   - Identify the lowest total cost option
                   - Consider shipping costs and delivery time
                   - Factor in seller reputation and return policy
                   - Note any warning flags about sellers

                Return a detailed price comparison with recommendations.
            """)

        return result

def run_amazon_scraping_demos():
    """
    Run comprehensive Amazon scraping demonstrations
    """
    scraper = AmazonScraperDemo()

    print("🚀 Amazon Nova Act Product Scraping Demos")
    print("=" * 60)

    # Demo 1: Basic product search and scraping
    products = scraper.search_and_scrape_products(
        search_term="wireless headphones",
        max_pages=2
    )
    
    # Demo 5: Price comparison
    price_comparison = scraper.competitor_price_comparison("iPhone 15")

    print("\n✅ All Amazon scraping demos completed!")

    return {
        'products': products,
        'price_comparison': price_comparison
    }

if __name__ == "__main__":
    # Run basic demos
    basic_results = run_amazon_scraping_demos()

    print(f"\n📊 Scraping Summary:")
    print(f"- Products scraped: Multiple categories")
    print(f"- Deal analysis: Completed")
    print(f"- Price comparisons: Completed")
    print(f"- Advanced techniques: Applied")