import requests
import os

NUM_PICS = 100
folder_name = 'professional_avatars'
API_URL = "https://randomuser.me/api/"

if not os.path.exists(folder_name):
    os.makedirs(folder_name)

for i in range(1, NUM_PICS + 1):
    try:
        response = requests.get(API_URL, params={'inc': 'picture'}, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        image_url = data['results'][0]['picture']['large']
        
        image_response = requests.get(image_url, stream=True, timeout=10)
        image_response.raise_for_status()

        file_path = os.path.join(folder_name, f'pro_pic_{i}.jpg')

        with open(file_path, 'wb') as file:
            for chunk in image_response.iter_content(chunk_size=8192):
                file.write(chunk)

    except requests.exceptions.RequestException as e:
        print(f"Error downloading image {i}: {e}")

print(f" Download complete! You should find {NUM_PICS} images in the '{folder_name}' folder.")