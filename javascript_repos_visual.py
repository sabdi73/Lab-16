"""
Program Name: lab 16
Author: said abdi
Purpose: plot top 30 github repos by stars
Date: 08/04/2025
"""

import requests
from matplotlib import pyplot as plt

url = "https://api.github.com/search/repositories?q=language:JavaScript&sort=stars"

response = requests.get(url)
response_dict = response.json()


repo_dicts = response_dict['items']

plt.xlabel('stars')
plt.tight_layout()
plt.show()