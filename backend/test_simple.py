import asyncio
import sys
import os

# Add backend to path
sys.path.insert(0, os.path.dirname(__file__))

from src.analysis.real_analyzer import RealWebAnalyzer

async def test():
    print("Testing website analyzer...")
    analyzer = RealWebAnalyzer()
    
    # Test with example.com
    result = await analyzer.analyze("https://example.com")
    
    print("\n" + "="*50)
    print("ANALYSIS RESULT")
    print("="*50)
    print(f"URL: {result.get('url')}")
    print(f"Status: {result.get('status_code')}")
    print(f"Title: {result.get('title')}")
    print(f"Response Time: {result.get('response_time_ms', 0):.2f}ms")
    print(f"HTML Size: {result.get('html_size', 0)} bytes")
    print(f"Forms Found: {result.get('total_forms', 0)}")
    print(f"Inputs Found: {result.get('total_inputs', 0)}")
    print(f"Buttons Found: {result.get('total_buttons', 0)}")
    print(f"Tech Stack: {', '.join(result.get('tech_stack', []))}")
    print(f"API Endpoints: {len(result.get('api_endpoints', []))}")
    print(f"Internal Links: {result.get('internal_links', 0)}")
    print(f"External Links: {result.get('external_links', 0)}")
    
    if result.get('forms'):
        print(f"\nFirst Form: {result['forms'][0].get('id', 'unnamed')}")
        print(f"  Inputs: {len(result['forms'][0].get('inputs', []))}")
    
    if result.get('api_endpoints'):
        print(f"\nSample API Endpoints:")
        for endpoint in result['api_endpoints'][:3]:
            print(f"  - {endpoint}")

if __name__ == "__main__":
    asyncio.run(test())