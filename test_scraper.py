import requests
import time

def fetch_jobs():
    url = "https://remoteok.com/api"
    
    # Send headers that make your script look like a real browser
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    print("Fetching jobs from live source...")
    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        data = response.json()
        # The first item is metadata, so slice [1:6] to see 5 jobs
        jobs = data[1:6]
        
        print(f"\n Successfully fetched {len(jobs)} jobs:\n")
        for job in jobs:
            print(f"• Role: {job.get('position')}")
            print(f"  Company: {job.get('company')}")
            print(f"  Location: {job.get('location')}")
            print(f"  Link: {job.get('url')}\n")
    else:
        print(f"Failed with status code: {response.status_code}")

if __name__ == "__main__":
    fetch_jobs()