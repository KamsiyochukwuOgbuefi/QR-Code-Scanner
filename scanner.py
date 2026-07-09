# Import libraries for QR code detection and URL handling
import cv2  # OpenCV for image processing and QR code detection
import webbrowser  # Built-in module to open URLs in the default browser
from urllib.parse import urlparse  # Parse and validate URLs


def scan_qr_code(image_path):
    """
    Scan a QR code from an image file and open the decoded URL in a browser.
    """
    try:
        # Load the image from the specified file path
        image = cv2.imread(image_path)

        # Check if the image was loaded successfully
        if image is None:
            print("Error: Could not load image. Check your file path.")
            return

        # Confirm successful image load and display dimensions (height, width, channels)
        print("Image loaded successfully!")
        print(image.shape)

        # Initialize the QR code detector
        detector = cv2.QRCodeDetector()
        # Detect and decode the QR code in the image
        # data: decoded content, points: corner locations, straight_qrcode: normalized QR image
        data, points, _ = detector.detectAndDecode(image)

        # If QR code was found and decoded successfully
        if data:
            # QR code found - display decoded content
            print("QR Code detected!")
            print("Decoded data:", data)

            # Parse the decoded data to validate if it's a URL
            parsed = urlparse(data)

            # Check if the decoded data is a valid URL (has scheme like http:// and domain)
            if parsed.scheme and parsed.netloc:
                # URL is valid - open it in the default web browser
                print("This looks like a valid URL. Opening in browser...")
                webbrowser.open(data)
            else:
                # Decoded content exists but is not a valid URL
                print("Decoded content is not a URL, so nothing to open.")
        else:
            # No QR code detected in the image
            print("No QR code found in the image.")

    except Exception as e:
        # Handle any errors that occur during image processing
        print("Something went wrong while processing the image:", e)


def main():
    # Path to the image file containing the QR code
    image_path = "images/raven.jpg"  # replace with your actual file path
    # Call the QR code scanner function
    scan_qr_code(image_path)


# Ensure main() only runs when the script is executed directly, not when imported
if __name__ == "__main__":
    main()