import requests
import os
from urllib.parse import urlparse
import hashlib

def is_image(headers):
    """
    Check if the response is an image by looking at the Content-Type header.
    """
    content_type = headers.get("Content-Type", "")
    return content_type.startswith("image/")

def generate_safe_filename(url, response):
    """
    Extract filename from URL, or generate one using hash if missing.
    """
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    # If no filename in URL, generate one using hash
    if not filename:
        file_ext = response.headers.get("Content-Type", "").split("/")[-1] or "jpg"
        filename = f"downloaded_{hashlib.md5(url.encode()).hexdigest()}.{file_ext}"

    return filename

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Ask for one or more URLs
    urls = input("Please enter one or more image URLs (separate with spaces): ").split()

    # Create directory if it doesn’t exist
    os.makedirs("Fetched_Images", exist_ok=True)

    # Track downloaded files to prevent duplicates
    downloaded_files = set()

    for url in urls:
        try:
            # Add headers to mimic a browser (fixes 403 Forbidden)
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                              "AppleWebKit/537.36 (KHTML, like Gecko) "
                              "Chrome/120.0.0.0 Safari/537.36"
            }
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()  # raise error for HTTP issues

            # Ensure it’s an image
            if not is_image(response.headers):
                print(f"✗ Skipped (not an image): {url}")
                continue

            # Generate filename safely
            filename = generate_safe_filename(url, response)
            filepath = os.path.join("Fetched_Images", filename)

            # Prevent duplicates
            if filename in downloaded_files or os.path.exists(filepath):
                print(f"✗ Skipped duplicate: {filename}")
                continue

            # Save image in binary mode
            with open(filepath, "wb") as f:
                f.write(response.content)

            downloaded_files.add(filename)
            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")

        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error for {url}: {e}")
        except Exception as e:
            print(f"✗ An unexpected error occurred for {url}: {e}")

    print("\nConnection strengthened. Community enriched.")
    print("A person is a person through other persons. - Ubuntu philosophy")

if __name__ == "__main__":
    main()

