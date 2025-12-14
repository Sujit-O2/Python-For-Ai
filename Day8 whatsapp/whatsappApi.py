import webbrowser
import urllib.parse

phone = "8144008742"
message = "Hello from my app"
url = f"https://wa.me/{phone}?text={urllib.parse.quote(message)}"

webbrowser.open(url)
