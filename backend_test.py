import requests
import sys
import json
from datetime import datetime

class VyblyAPITester:
    def __init__(self, base_url="http://localhost:8001"):
        self.base_url = base_url
        self.tests_run = 0
        self.tests_passed = 0

    def run_test(self, name, method, endpoint, expected_status, data=None, headers=None):
        """Run a single API test"""
        url = f"{self.base_url}/{endpoint}" if not endpoint.startswith('http') else endpoint
        if headers is None:
            headers = {'Content-Type': 'application/json'}

        self.tests_run += 1
        print(f"\n🔍 Testing {name}...")
        print(f"   URL: {url}")
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, timeout=10)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=headers, timeout=30)

            success = response.status_code == expected_status
            if success:
                self.tests_passed += 1
                print(f"✅ Passed - Status: {response.status_code}")
                try:
                    response_data = response.json()
                    print(f"   Response: {json.dumps(response_data, indent=2)[:200]}...")
                except:
                    print(f"   Response: {response.text[:200]}...")
            else:
                print(f"❌ Failed - Expected {expected_status}, got {response.status_code}")
                print(f"   Response: {response.text[:200]}...")

            return success, response.json() if response.headers.get('content-type', '').startswith('application/json') else response.text

        except requests.exceptions.Timeout:
            print(f"❌ Failed - Request timeout")
            return False, {}
        except Exception as e:
            print(f"❌ Failed - Error: {str(e)}")
            return False, {}

    def test_health_endpoint(self):
        """Test the /health endpoint"""
        return self.run_test(
            "Health Check",
            "GET",
            "health",
            200
        )

    def test_root_endpoint(self):
        """Test the root endpoint"""
        return self.run_test(
            "Root Endpoint",
            "GET",
            "",
            200
        )

    def test_chat_endpoint(self, prompt="hello"):
        """Test the /api/chat endpoint"""
        return self.run_test(
            "Chat Endpoint",
            "POST",
            "api/chat",
            200,
            data={"prompt": prompt, "session_id": "test-session"}
        )

    def test_frontend_reachability(self):
        """Test if frontend is reachable"""
        return self.run_test(
            "Frontend Reachability",
            "GET",
            "http://localhost:3000",
            200
        )

def main():
    print("🚀 Starting Vybly API Tests")
    print("=" * 50)
    
    # Setup
    tester = VyblyAPITester()
    
    # Test 1: Health endpoint
    print("\n📋 Test 1: Backend Health Check")
    health_success, health_response = tester.test_health_endpoint()
    
    # Test 2: Root endpoint
    print("\n📋 Test 2: Backend Root Endpoint")
    root_success, root_response = tester.test_root_endpoint()
    
    # Test 3: Chat endpoint with mock prompt
    print("\n📋 Test 3: Chat Endpoint with 'hello' prompt")
    chat_success, chat_response = tester.test_chat_endpoint("hello")
    
    # Test 4: Frontend reachability
    print("\n📋 Test 4: Frontend Reachability")
    frontend_success, frontend_response = tester.test_frontend_reachability()
    
    # Print results
    print("\n" + "=" * 50)
    print("📊 TEST RESULTS SUMMARY")
    print("=" * 50)
    print(f"Tests passed: {tester.tests_passed}/{tester.tests_run}")
    
    # Detailed results
    results = {
        "health_endpoint": health_success,
        "root_endpoint": root_success, 
        "chat_endpoint": chat_success,
        "frontend_reachable": frontend_success
    }
    
    for test_name, success in results.items():
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{test_name}: {status}")
    
    # Check if all critical tests passed
    critical_tests = ["health_endpoint", "chat_endpoint", "frontend_reachable"]
    critical_passed = all(results[test] for test in critical_tests)
    
    if critical_passed:
        print("\n🎉 All critical tests passed! Vybly is ready to vibe!")
    else:
        print("\n⚠️  Some critical tests failed. Check the issues above.")
    
    return 0 if critical_passed else 1

if __name__ == "__main__":
    sys.exit(main())