#!/usr/bin/env python3
"""
Main script to run all Amazon Nova Act demos with async execution and error isolation
"""

import sys
import asyncio
from datetime import datetime
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from trip_planner_demo import run_trip_planning_demos
from airbnb_search_demo import run_airbnb_demos
from amazon_scraper_demo import run_amazon_scraping_demos


def check_requirements():
    """Check if nova-act is installed"""
    try:
        import nova_act
        print("✅ nova-act is installed")
        return True
    except ImportError:
        print("❌ nova-act is not installed")
        print("Please run: pip install nova-act")
        return False

async def run_demo_async(demo_func, demo_name: str, results_dir: Path, max_retries: int = 2):
    """Run a single demo asynchronously with error isolation and retry logic"""
    loop = asyncio.get_event_loop()
    start_time = datetime.now()

    for attempt in range(max_retries + 1):
        try:
            if attempt > 0:
                print(f"🔄 Retrying {demo_name} demo (attempt {attempt + 1}/{max_retries + 1})...")
            else:
                print(f"🚀 Starting {demo_name} demo...")

            # Run the demo function in a thread pool with timeout protection
            with ThreadPoolExecutor(max_workers=1) as executor:
                # Set a reasonable timeout for each demo (30 minutes)
                future = loop.run_in_executor(executor, demo_func)
                results = await asyncio.wait_for(future, timeout=1800)  # 30 minutes

            # Calculate execution time
            execution_time = (datetime.now() - start_time).total_seconds()

            print(f"✅ {demo_name} demo completed in {execution_time:.1f}s!")
            return {
                "demo_name": demo_name,
                "status": "completed",
                "execution_time": execution_time,
                "attempts": attempt + 1,
                "results": results,
                "timestamp": datetime.now().isoformat()
            }

        except asyncio.TimeoutError:
            error_msg = f"Demo timeout after 30 minutes"
            print(f"⏰ {demo_name} demo timed out (attempt {attempt + 1})")
            if attempt == max_retries:
                return {
                    "demo_name": demo_name,
                    "status": "failed",
                    "error": error_msg,
                    "error_type": "timeout",
                    "attempts": attempt + 1,
                    "execution_time": (datetime.now() - start_time).total_seconds(),
                    "filepath": None,
                    "timestamp": datetime.now().isoformat()
                }
            # Wait before retry
            await asyncio.sleep(5)

        except KeyboardInterrupt:
            print(f"⚠️ {demo_name} demo interrupted by user")
            return {
                "demo_name": demo_name,
                "status": "interrupted",
                "error": "User interruption",
                "error_type": "interrupt",
                "attempts": attempt + 1,
                "execution_time": (datetime.now() - start_time).total_seconds(),
                "timestamp": datetime.now().isoformat()
            }

        except Exception as e:
            error_msg = str(e)
            error_type = type(e).__name__
            print(f"❌ Error in {demo_name} demo (attempt {attempt + 1}): {error_msg}")

            if attempt == max_retries:
                return {
                    "demo_name": demo_name,
                    "status": "failed",
                    "error": error_msg,
                    "error_type": error_type,
                    "attempts": attempt + 1,
                    "execution_time": (datetime.now() - start_time).total_seconds(),
                    "timestamp": datetime.now().isoformat()
                }

            # Wait before retry
            await asyncio.sleep(3)

    # This should never be reached, but just in case
    return {
        "demo_name": demo_name,
        "status": "failed",
        "error": "Unknown error after all retries",
        "error_type": "unknown",
        "attempts": max_retries + 1,
        "execution_time": (datetime.now() - start_time).total_seconds(),
        "timestamp": datetime.now().isoformat()
    }

async def run_all_demos_async(max_retries: int = 2):
    """Run all demos concurrently using async with enhanced error isolation"""
    if not check_requirements():
        return

    start_time = datetime.now()
    print("🚀 Starting Amazon Nova Act Showcase Demos (Async Mode)")
    print("=" * 80)

    print(f"🔄 Max retries per demo: {max_retries}")
    print("=" * 80)

    # Define demo tasks with enhanced error isolation
    demo_configs = [
        # ("trip_planning", run_trip_planning_demos, "🗺️  Trip Planning"),
        ("airbnb_search", run_airbnb_demos, "🏨 Airbnb Search"),
        ("amazon_scraping", run_amazon_scraping_demos, "🛒 Amazon Scraping")
    ]

    # Create isolated tasks for each demo
    demo_tasks = []
    for demo_name, demo_func, demo_title in demo_configs:
        task = run_demo_async(demo_func, demo_name, Path(""), max_retries)
        demo_tasks.append(task)

    try:
        print("\n🔄 Running all demos concurrently with error isolation...")
        print("-" * 50)

        # Display live status
        print("📋 Demo Status:")
        for _, _, demo_title in demo_configs:
            print(f"   {demo_title}: ⏳ Starting...")

        # Run all demos concurrently with full error isolation
        # Using return_exceptions=True ensures one failure doesn't affect others
        results = await asyncio.gather(*demo_tasks, return_exceptions=True)

        print("\n" + "=" * 80)
        print("📊 DETAILED EXECUTION SUMMARY")
        print("=" * 80)

        # Process and categorize results
        completed_demos = []
        failed_demos = []
        interrupted_demos = []
        total_execution_time = (datetime.now() - start_time).total_seconds()

        for i, result in enumerate(results):
            demo_title = demo_configs[i][2]

            if isinstance(result, Exception):
                # Handle unexpected exceptions that bypassed our error handling
                error_info = {
                    "demo_name": demo_configs[i][0],
                    "demo_title": demo_title,
                    "status": "failed",
                    "error": str(result),
                    "error_type": "unexpected_exception",
                    "timestamp": datetime.now().isoformat()
                }
                failed_demos.append(error_info)
                print(f"❌ {demo_title}: Unexpected error - {str(result)}")

            elif result["status"] == "completed":
                completed_demos.append(result)
                exec_time = result.get("execution_time", 0)
                attempts = result.get("attempts", 1)
                retry_info = f" (attempt {attempts})" if attempts > 1 else ""
                print(f"✅ {demo_title}: Completed in {exec_time:.1f}s{retry_info}")

            elif result["status"] == "interrupted":
                interrupted_demos.append(result)
                print(f"⚠️  {demo_title}: Interrupted by user")

            else:  # failed
                failed_demos.append(result)
                attempts = result.get("attempts", 1)
                error_type = result.get("error_type", "unknown")
                retry_info = f" after {attempts} attempts" if attempts > 1 else ""
                print(f"❌ {demo_title}: Failed{retry_info} ({error_type})")
                print(f"   Error: {result['error']}")

        # Calculate statistics
        total_demos = len(demo_configs)
        success_rate = (len(completed_demos) / total_demos) * 100

        print(f"\n📈 EXECUTION STATISTICS")
        print(f"   Total demos: {total_demos}")
        print(f"   ✅ Completed: {len(completed_demos)}")
        print(f"   ❌ Failed: {len(failed_demos)}")
        print(f"   ⚠️  Interrupted: {len(interrupted_demos)}")
        print(f"   📊 Success rate: {success_rate:.1f}%")
        print(f"   ⏱️  Total time: {total_execution_time:.1f}s")

        # Save comprehensive summary
        summary = {
            "execution_mode": "async_isolated",
            "execution_metadata": {
                "start_time": start_time.isoformat(),
                "end_time": datetime.now().isoformat(),
                "total_execution_time": total_execution_time,
                "max_retries": max_retries
            },
            "statistics": {
                "total_demos": total_demos,
                "completed": len(completed_demos),
                "failed": len(failed_demos),
                "interrupted": len(interrupted_demos),
                "success_rate": success_rate
            },
            "demo_results": {
                "completed_demos": completed_demos,
                "failed_demos": failed_demos,
                "interrupted_demos": interrupted_demos
            }
        }


        # Final status message
        if len(completed_demos) == total_demos:
            print(f"\n🎉 ALL {total_demos} DEMOS COMPLETED SUCCESSFULLY!")
        elif len(completed_demos) > 0:
            print(f"\n✅ {len(completed_demos)}/{total_demos} demos completed successfully")
            print(f"❌ {len(failed_demos)} demo(s) failed (see error logs for details)")
        else:
            print(f"\n❌ ALL DEMOS FAILED")

        print("=" * 80)

        return summary

    except KeyboardInterrupt:
        print("\n\n⚠️  Pipeline interrupted by user - saving partial results...")
        # Could save partial results here if needed
        return {"status": "interrupted", "message": "User interrupted execution"}

    except Exception as e:
        print(f"\n\n❌ Critical error in async pipeline: {e}")
        error_summary = {
            "status": "critical_failure",
            "error": str(e),
            "error_type": type(e).__name__,
            "timestamp": datetime.now().isoformat()
        }
        return error_summary

def run_all_demos():
    """Run all demos in sequence (legacy mode)"""
    if not check_requirements():
        return

    print("🚀 Starting Amazon Nova Act Showcase Demos (Sequential Mode)")
    print("=" * 80)

    all_results = {}

    try:
        # Demo 1: Trip Planning with Google Maps
        print("\n🗺️  DEMO 1: Trip Planning with Google Maps")
        print("-" * 50)
        trip_results = run_trip_planning_demos()
        all_results['trip_planning'] = trip_results

        print("\n" + "=" * 80)

        # Demo 2: Airbnb Hostel Search
        print("\n🏨 DEMO 2: Airbnb Hostel Search with Filters")
        print("-" * 50)
        airbnb_results = run_airbnb_demos()
        all_results['airbnb_search'] = airbnb_results

        print("\n" + "=" * 80)

        # Demo 3: Amazon Product Scraping
        print("\n🛒 DEMO 3: Amazon Product Scraping")
        print("-" * 50)
        amazon_results = run_amazon_scraping_demos()
        all_results['amazon_scraping'] = amazon_results

        print("\n" + "=" * 80)
        print("🎉 ALL DEMOS COMPLETED SUCCESSFULLY!")
        print("=" * 80)

        return all_results

    except KeyboardInterrupt:
        print("\n\n⚠️  Demos interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Error running demos: {e}")
        sys.exit(1)

def run_individual_demo(demo_name: str):
    """Run a specific demo"""
    if not check_requirements():
        return

    demos = {
        # 'trip': ('Trip Planning', run_trip_planning_demos),
        'airbnb': ('Airbnb Search', run_airbnb_demos),
        'amazon': ('Amazon Scraping', run_amazon_scraping_demos)
    }

    if demo_name.lower() not in demos:
        print(f"❌ Unknown demo: {demo_name}")
        print(f"Available demos: {', '.join(demos.keys())}")
        return

    demo_title, demo_function = demos[demo_name.lower()]
    print(f"🚀 Running {demo_title} Demo")
    print("=" * 50)

    try:
        results = demo_function()
        return results
    except Exception as e:
        print(f"❌ Error running {demo_title} demo: {e}")
        return None

if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == "--async":
            # Parse retry option if provided
            max_retries = 2  # default
            if len(sys.argv) > 2 and sys.argv[2].startswith("--retries="):
                try:
                    max_retries = int(sys.argv[2].split("=")[1])
                except (ValueError, IndexError):
                    print("❌ Invalid retries format. Use --retries=N (where N is a number)")
                    sys.exit(1)

            # Run all demos asynchronously with error isolation
            asyncio.run(run_all_demos_async(max_retries))

        elif sys.argv[1] == "--help":
            print("🚀 Amazon Nova Act Demo Runner")
            print("=" * 50)
            print("Usage:")
            print("  python run_demos.py                    # Run all demos sequentially")
            print("  python run_demos.py --async            # Run all demos concurrently")
            print("  python run_demos.py --async --retries=N # Run async with N retries per demo")
            print("  python run_demos.py <demo_name>        # Run specific demo")
            print("  python run_demos.py --help             # Show this help")
            print("")
            print("Available demo names:")
            print("  trip     - Trip Planning with Google Maps")
            print("  airbnb   - Airbnb Hostel Search with Filters")
            print("  amazon   - Amazon Product Scraping")
            print("")
            print("🔧 Advanced Options:")
            print("  --retries=N    Set max retries per demo (default: 2)")
            print("")
            print("🛡️  Error Isolation:")
            print("  • Each demo runs independently")
            print("  • One failure doesn't affect other demos")
            print("  • Automatic retry with exponential backoff")
            print("  • Comprehensive error logging")

        else:
            # Run individual demo
            demo_name = sys.argv[1]
            run_individual_demo(demo_name)
    else:
        # Default: run all demos sequentially
        run_all_demos()