from monsterapi import client
import requests
import webbrowser
# MonsterAPI key
api_key = 'your api key'

# Initialize client
monster_clint = client(api_key)

#prompt
prompt = input("Prompt: ")

# Model
model = 'txt2img'

#input data
input_data = {
    'prompt': f'{prompt}',
    'negprompt': 'bad anatomy',
    'samples': 1,
    'steps': 50,
    'aspect_ratio': 'square',
    'guidance_scale': 7.5,
    'seed': 2414,
}

result = monster_clint.generate(model, input_data)

img_url = result['output'][0]

file_name = "generated_image.jpg"

# Download the image
response = requests.get(img_url)

if response.status_code == 200:
    with open(file_name, 'wb') as file:
        file.write(response.content)
    print("Image downloaded")

    #open the image
    webbrowser.open(file_name)

else:
    print("Failed to download")