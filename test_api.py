#!/usr/bin/env python3
"""
Test script for Late Show API endpoints
"""
import requests
import json
import time
import subprocess
import signal
import os
from threading import Thread

def start_server():
    """Start the Flask server in background"""
    return subprocess.Popen(['python3', 'app.py'], 
                          stdout=subprocess.PIPE, 
                          stderr=subprocess.PIPE)

def test_endpoints():
    """Test all API endpoints"""
    base_url = "http://localhost:5000"
    
    # Wait for server to start
    time.sleep(2)
    
    print("Testing Late Show API Endpoints...")
    print("=" * 50)
    
    # Test GET /episodes
    print("\n1. Testing GET /episodes")
    try:
        response = requests.get(f"{base_url}/episodes")
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"Episodes found: {len(data)}")
            if data:
                print(f"Sample episode: {data[0]}")
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Test GET /episodes/1
    print("\n2. Testing GET /episodes/1")
    try:
        response = requests.get(f"{base_url}/episodes/1")
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"Episode 1 appearances: {len(data.get('appearances', []))}")
            print(f"Episode data: {json.dumps(data, indent=2)}")
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Test GET /episodes/999 (not found)
    print("\n3. Testing GET /episodes/999 (should return 404)")
    try:
        response = requests.get(f"{base_url}/episodes/999")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Test GET /guests
    print("\n4. Testing GET /guests")
    try:
        response = requests.get(f"{base_url}/guests")
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"Guests found: {len(data)}")
            if data:
                print(f"Sample guest: {data[0]}")
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Test POST /appearances (valid)
    print("\n5. Testing POST /appearances (valid data)")
    try:
        new_appearance = {
            "rating": 5,
            "episode_id": 2,
            "guest_id": 1
        }
        response = requests.post(f"{base_url}/appearances", 
                               json=new_appearance,
                               headers={'Content-Type': 'application/json'})
        print(f"Status: {response.status_code}")
        if response.status_code == 201:
            data = response.json()
            print(f"Created appearance: {json.dumps(data, indent=2)}")
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Test POST /appearances (invalid rating)
    print("\n6. Testing POST /appearances (invalid rating)")
    try:
        invalid_appearance = {
            "rating": 6,  # Invalid rating
            "episode_id": 1,
            "guest_id": 1
        }
        response = requests.post(f"{base_url}/appearances", 
                               json=invalid_appearance,
                               headers={'Content-Type': 'application/json'})
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "=" * 50)
    print("API Testing Complete!")

if __name__ == "__main__":
    # Start server
    server_process = start_server()
    
    try:
        # Run tests
        test_endpoints()
    finally:
        # Clean up server
        server_process.terminate()
        server_process.wait()