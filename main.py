import requests 
import json
from datetime import datetime,date,timedelta
import time
import os
today = datetime.today()
formated_today = today.strftime(r'%Y-%m-%d')


date_of_update = formated_today.replace('-','')


#--------DATE TIME INFO ABOVE--
user_params = {'token' : os.environ['PIXE_TOKEN'] , 'username' : 'kryox80' , 'agreeTermsOfService' : 'yes' , 'notMinor' : 'yes','thanksCode' : 'Thos is the thanks code'}

graph_header = {'X-USER-TOKEN' : user_params['token']}
graph_payload = {'id' : 'coding-time' , 
'name' : 'Time spent coding' , 
'unit' : 'hours' , 
'type' : 'float' ,
 'color' : 'kuro' ,
  'description' : 'no matter how ridiculous the odds may seem, within us resides the power to overcome these challenges and achieve something beautiful. That one day, we will look back at where we started and be amazed by how far we have come.',
  'startOnMonday' : True}

des_payload = {'description' : 'no matter how ridiculous the odds may seem, within us resides the power to overcome these challenges and achieve something beautiful. That one day, we will look back at where we started and be amazed by how far we have come.'}

user_creation_url = 'https://pixe.la/v1/users'
graph_url = f'https://pixe.la/v1/users/{user_params['username']}/graphs/'
des_url = f'https://pixe.la/v1/users/{user_params['username']}/graphs/{graph_payload['id']}'


pixel_post_url = f'https://pixe.la/v1/users/{user_params['username']}/graphs/{graph_payload['id']}'

hours_coding = float(input('how many hours did u code tday: '))

hours_coding = str(hours_coding)
time.sleep(1)

pixel_post = {'date' : date_of_update , 'quantity' : hours_coding }


#post_response = requests.post(url=graph_url,headers = graph_header,json=graph_payload)
#update_description = requests.put(url=des_url,headers=graph_header,json=des_payload)

pixel_post = requests.post(url=pixel_post_url,headers=graph_header,json=pixel_post)

time.sleep(1)
print('Hours logged warrior :]')

print(pixel_post.text)