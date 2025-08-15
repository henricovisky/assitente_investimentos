import requests
from bs4 import BeautifulSoup
import pandas as pd

class DataFetcher:
    def __init__(self, user_agent):
        self.user_agent = user_agent

    def fetch_data(self, url):
        headers = {'User-Agent': self.user_agent}
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.text

    def parse_table(self, html):
        soup = BeautifulSoup(html, 'lxml')
        table = soup.find_all('table')[0]
        return pd.read_html(str(table), decimal=',', thousands='.')[0]