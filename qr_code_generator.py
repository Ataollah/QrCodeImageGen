
import qrcode
import tldextract
import urllib.parse
import os

def extract_domain_only(url):
    ext = tldextract.extract(url)
    return ext.domain

def is_valid_url(url):
    parsed = urllib.parse.urlparse(url)
    return all([parsed.scheme, parsed.netloc])

def get_user_url():
    while True:
        print("Please enter your URL:")
        url = input().strip()
        if not url.startswith("http://") and not url.startswith("https://"):
            url = "https://" + url
        if is_valid_url(url):
            return url
        else:
            print("Error: Please enter a valid URL.")

def generate_qr_code(url, output_dir="QrCodeImages"):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    os.makedirs(output_dir, exist_ok=True)
    filename = f"{output_dir}/{extract_domain_only(url)}.png"
    img.save(filename)
    return filename

def main():
    print("Welcome to the QR Code Generator!")
    url = get_user_url()
    print("Generating QR code...")
    filename = generate_qr_code(url)
    print(f"QR code generated and saved as '{filename}'")

if __name__ == "__main__":
    main()