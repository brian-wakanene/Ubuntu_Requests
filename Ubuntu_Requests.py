import requests
import os
from urllib.parse import urlparse

def create_directory():
    """Create Fetched_Images directory if it doesn't exist."""
    os.makedirs("Fetched_Images", exist_ok=True)

def get_filename_from_url(url):
    """Extract or generate a filename from the URL."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    
  
    if not filename or not re.search(r'\.(jpg|jpeg|png|gif|bmp)$', filename, re.IGNORECASE):
        domain = parsed_url.netloc.replace('.', '_')
        extension = '.jpg'  
        filename = f"{domain}_{len(os.listdir('Fetched_Images')) + 1}{extension}"
    
  
    filename = re.sub(r'[^\w\-\.]', '_', filename)
    return filename

def download_image(url):
    """Download image from URL and save to Fetched_Images directory."""
    try:
       
        response = requests.get(url, timeout=10)
        response.raise_for_status()  
        
      
        filename = get_filename_from_url(url)
        file_path = os.path.join("Fetched_Images", filename)
        
        
        with open(file_path, 'wb') as f:
            f.write(response.content)
        
        print(f"Successfully downloaded {filename} to Fetched_Images/")
        return True
        
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("Error: Failed to connect to the server. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("Error: The request timed out.")
    except requests.exceptions.RequestException as err:
        print(f"Error downloading image: {err}")
    except IOError as io_err:
        print(f"Error saving image: {io_err}")
    
    return False

def main():
    """Main function to handle user input and orchestrate image download."""
    print("Ubuntu Image Downloader - Lets connects")
    
  
    create_directory()
    
    while True:
        url = input("\nEnter the image URL (or 'quit' to exit): ").strip()
        
        if url.lower() == 'quit':
            print("Thank you for using Ubuntu Image Downloader!")
            break
            
        if not url:
            print("Error: Please enter a valid URL")
            continue
            
       
        success = download_image(url)
        
        if not success:
            print("Please try another URL or check the image format")

if __name__ == "__main__":
    main()