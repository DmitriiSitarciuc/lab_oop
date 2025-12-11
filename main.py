import argparse
import json
import os
import sys


def create_sample_data():
    """Create sample car data for testing"""
    sample_cars = [
        {
            "id": 1,
            "type": "ELECTRIC",
            "passengers": "PEOPLE",
            "isDining": False,
            "consumption": 42
        },
        {
            "id": 2,
            "type": "ELECTRIC",
            "passengers": "PEOPLE",
            "isDining": False,
            "consumption": 26
        },
        {
            "id": 3,
            "type": "GAS",
            "passengers": "ROBOTS",
            "isDining": True,
            "consumption": 41
        }
    ]
    
    # Save to file
    with open("cars.json", "w") as f:
        json.dump(sample_cars, f, indent=2)
    
    print("Created sample cars.json file with 3 cars")
    
    # Also create individual files for async simulation
    os.makedirs("queue", exist_ok=True)
    for i, car in enumerate(sample_cars, 1):
        with open(f"queue/Car{i}.json", "w") as f:
            json.dump(car, f)
    
    print("Created individual car files in 'queue' folder")


def run_tests():
    """Run tests"""
    print("Running tests...")
    
    # Импортируем тесты внутри функции
    from tests import TestQueueImplementations, TestCarStation, TestSemaphore
    
    import unittest
    loader = unittest.TestLoader()
    
    suite = unittest.TestSuite()
    suite.addTests(loader.loadTestsFromTestCase(TestQueueImplementations))
    suite.addTests(loader.loadTestsFromTestCase(TestCarStation))
    suite.addTests(loader.loadTestsFromTestCase(TestSemaphore))
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result.wasSuccessful()


def run_sync_version():
    """Run synchronous version"""
    print("Running synchronous scheduler...")
    
    # Импортируем здесь
    from scheduler import SynchronousScheduler
    
    scheduler = SynchronousScheduler("cars.json")
    scheduler.run()


def main():
    parser = argparse.ArgumentParser(description="Car Service Laboratory")
    parser.add_argument("--mode", choices=["sync", "test", "create-sample"], 
                       default="sync", help="Run mode")
    
    args = parser.parse_args()
    
    if args.mode == "test":
        success = run_tests()
        sys.exit(0 if success else 1)
    
    elif args.mode == "create-sample":
        create_sample_data()
    
    else:  # sync
        run_sync_version()


if __name__ == "__main__":
    main()