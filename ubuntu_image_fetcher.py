import os
import requests
from urllib.parse import urlparse
from pathlib import Path

def fetch_image():
    """
    Ubuntu-Inspired Image Fetcher
    Embodying the spirit of Ubuntu: "I am because we are"
    """
    print("Ubuntu-Inspired Image Fetcher")
    print("=" * 40)
    print("In the spirit of community and sharing, let's respectfully fetch an image from the web.\n")
    
    # Get URL from user
    url = input("Please enter the URL of the image you'd like to fetch: ").strip()
    
    # Validate URL
    if not url:
        print("No URL provided. Please try again.")
        return
    
    # Create directory for fetched images
    try:
        os.makedirs("Fetched_Images", exist_ok=True)
        print("✓ Fetched_Images directory ready")
    except OSError as e:
        print(f"✗ Could not create directory: {e}")
        return
    
    # Attempt to fetch the image
    try:
        print("Connecting to the global community...")
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise exception for HTTP errors
        
        # Determine filename
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        if not filename:
            filename = "ubuntu_image.jpg"
        elif not any(filename.lower().endswith(ext) for ext in ['.jpg', '.jpeg', '.png', '.gif', '.bmp']):
            filename += ".jpg"
        
        filepath = os.path.join("Fetched_Images", filename)
        
        # Ensure unique filename
        counter = 1
        while os.path.exists(filepath):
            name, ext = os.path.splitext(filename)
            filepath = os.path.join("Fetched_Images", f"{name}_{counter}{ext}")
            counter += 1
        
        # Save the image
        with open(filepath, 'wb') as f:
            f.write(response.content)
        
        print(f"✓ Image successfully fetched and saved as '{os.path.basename(filepath)}'")
        print("Thank you for participating in the sharing community!")
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Could not fetch image: {e}")
        print("Please check the URL and try again. Remember to respect the resources of our global community.")
    except Exception as e:
        print(f"✗ An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()