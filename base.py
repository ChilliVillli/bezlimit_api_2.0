import asyncio
import requests
import time
from fake_useragent import UserAgent
from utils import fetch_json

ua = UserAgent()


async def base_numbers(pages, data_us, current_phones, known_phones):

    for key, values in pages.items():
        
        if values == 0:
            values += 1

        for page_count in range(1, values + 2):
                    
            api_url = f"https://site-api.bezlimit.ru/v1/phones?phone_pattern=&mask_categories={data_us['categorys']}&tariff_prices={data_us['price']}&group_by=mask-category&page={page_count}&expand=tariff,region&per_page=50"
            headers = {
                "User-Agent": ua.random,
                "Accept": "application/json",
            }

            try:

                data = await fetch_json(api_url, headers)
                await asyncio.sleep(5)

                if data_us['categorys'] == '':
                    current_phones = [
                        item['phone']
                        for item in data.get(key, {}).get('items', [])
                        if 'phone' in item
                    ]
                else:
                    current_phones = [
                        item['phone']
                        for item in data.get(data_us['categorys'], {}).get('items', [])
                        if 'phone' in item
                    ]

                # Обновляем список только уникальными номерами
                known_phones.update(current_phones)

            except Exception as e:
                print(f"Ошибка мониторинга: {e}")
                await asyncio.sleep(5)

