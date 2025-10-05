import requests
import os
from urllib.parse import urlparse
import hashlib

def fetch_image(url):
    """
    Download a single image from the provided URL.
    Includes error handling, duplicate prevention, and header checks.
    """
    try:
        # Basic safety precaution
        if not url.lower().startswith(("http://", "https://")):
            print(f"✗ Skipping invalid or unsafe URL: {url}")
            return

        # Create directory if not exists
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch image
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        # Check headers before saving
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipping non-image URL: {url} (Content-Type: {content_type})")
            return

        # Extract filename or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path) or "downloaded_image.jpg"

        # Generate a hash of the content to prevent duplicates
        file_hash = hashlib.md5(response.content).hexdigest()
        filepath = os.path.join("Fetched_Images", filename)

        # Check if duplicate already exists
        if os.path.exists(filepath):
            with open(filepath, 'rb') as existing:
                existing_hash = hashlib.md5(existing.read()).hexdigest()
                if existing_hash == file_hash:
                    print(f"↺ Duplicate found, skipping: {filename}")
                    return

        # Save the image
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error while fetching {url}: {e}")
    except Exception as e:
        print(f"✗ Unexpected error while processing {url}: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Get multiple URLs from user
    urls = input("Please enter image URLs separated by commas: ").split(",")

    for url in urls:
        url = url.strip()
        if url:
            fetch_image(url)

    print("\nConnection strengthened. Community enriched.")
    print("Ubuntu: I am because we are 🌍")


if __name__ == "__main__":
  main()