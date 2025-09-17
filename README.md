# Ubuntu Image Fetcher

> *"I am because we are." – Ubuntu Philosophy*

Ubuntu Image Fetcher is a Python tool for **mindfully collecting images from the web**.  
It connects to the global community of the internet, respectfully fetches shared resources, and organizes them for later sharing.

---

## Features

- 📥 Fetches one or multiple images from the web.  
- 📂 Saves them neatly in a folder called **Fetched_Images**.  
- 🛡️ Implements precautions when downloading from unknown sources.  
- 🔍 Prevents duplicate downloads.  
- ✅ Checks HTTP headers to ensure only images are saved.  
- 🤝 Built with the Ubuntu principles of **community, respect, sharing, and practicality**.

---

## Requirements

- Python 3.7+  
- [requests](https://pypi.org/project/requests/) library  

Install dependencies (only once):  
```bash
pip install requests
Usage
Clone this repository:

bash
Copy code
git clone https://github.com/yourusername/Ubuntu_Requests.git
cd Ubuntu_Requests
Run the program:

bash
Copy code
python ubuntu_fetcher.py
Enter one or more image URLs (separate with spaces). Example:

nginx
Copy code
Please enter one or more image URLs (separate with spaces): 
https://example.com/image1.jpg https://example.com/image2.png
The output will look like this:

pgsql
Copy code
✓ Successfully fetched: image1.jpg
✓ Image saved to Fetched_Images/image1.jpg
✗ Skipped duplicate: image2.png

Connection strengthened. Community enriched.
A person is a person through other persons. - Ubuntu philosophy
Ubuntu Principles in Action
Community: Connects to the wider web community to fetch shared resources.

Respect: Handles errors gracefully without crashing.

Sharing: Organizes fetched images into a common directory for reuse.

Practicality: Provides a real-world tool for mindful image collection.

Security Precautions
Uses a User-Agent header to mimic a browser and avoid forbidden requests.

Times out requests after 10 seconds to prevent hanging.

Checks the Content-Type header to ensure files are images.

Prevents overwriting and duplicate downloads using hashing.

Example Test Links
Try with an image from Wikimedia:

ruby
Copy code
https://upload.wikimedia.org/wikipedia/commons/3/3f/Fronalpstock_big.jpg
License
This project is for educational purposes.
You are free to use, modify, and share it in the spirit of Ubuntu.