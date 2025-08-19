import asyncio
import aiohttp
import math
from fake_useragent import UserAgent
from base import base_numbers
from utils import fetch_json


ua = UserAgent()
current_phones = []
known_phones = set()
stop_event = asyncio.Event()

cic = {
    0: 'brilliant,brilliant_super',
    1: 'platinum,platinum_lite',
    2: 'gold',
    3: 'silver,silver_special,silver_special_2',
    4: 'bronze,bronze_vip,bronze AAA'
}

count_dict = {}

async def get_phone_numbers_from_api(data_us, bot=None, chat_id=None):
    stop_event.clear()
    """Запуск первичного поиска и мониторинга новых номеров."""
    api_url = (
        f"https://site-api.bezlimit.ru/v1/phones?"
        f"phone_pattern=&mask_categories={data_us['categorys']}"
        f"&tariff_prices={data_us['price']}"
        f"&group_by=mask-category&expand=tariff,region&per_page=50"
    )

    headers = {
        "User-Agent": ua.random,
        "Accept": "application/json",
    }
    
    try:
        data = await fetch_json(api_url, headers)
        await asyncio.sleep(2)

        if data_us['categorys'] == '':
            for i in range(5):
                try:
                    count_dict[list(data.keys())[i]] = math.ceil(
                        data[cic[i]]["_meta"]["totalCount"] / 50
                    )
                except KeyError:
                    continue
            pages = count_dict
        else:
            count_dict[data_us['categorys']] = math.ceil(
                data[data_us['categorys']]["_meta"]["totalCount"] / 50
            )
            pages = count_dict

        await base_numbers(pages, data_us, current_phones, known_phones)
        await monitor_new_numbers(
            pages, data_us, current_phones, known_phones, bot=bot, chat_id=chat_id
        )

    except Exception as e:
        await bot.send_message(chat_id, f"Ошибка при запросе к API: {e}")
        return []

async def monitor_new_numbers(pages, data_us, current_phones, known_phones, bot=None, chat_id=None):

    """Постоянный мониторинг новых номеров."""
    headers = {
        "User-Agent": ua.random,
        "Accept": "application/json",
    }

    await bot.send_message(chat_id, f"\nВ базе {len(known_phones)} номеров!")

    while not stop_event.is_set():

        for key, values in pages.items():
            if values == 0:
                values = 1

            for page_count in range(1, values + 2):

                if stop_event.is_set():
                    return

                api_url = (
                    f"https://site-api.bezlimit.ru/v1/phones?"
                    f"phone_pattern=&mask_categories={data_us['categorys']}"
                    f"&tariff_prices={data_us['hidden']}"
                    f"&group_by=mask-category&page={page_count}"
                    f"&expand=tariff,region&per_page=50"
                )

                try:
                    data = await fetch_json(api_url, headers)
                    await asyncio.sleep(3)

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

                    # Находим новые номера
              
                    new_phones = [phone for phone in current_phones if phone not in known_phones]

                    if new_phones:
                        known_phones.update(new_phones)
 
                        for phone in new_phones:
                            if bot and chat_id:
                                try:
                                    await bot.send_message(chat_id, f"Новый номер: {phone}")
                                except Exception as e:
                                    print(f"Ошибка отправки в Telegram: {e}")

                    # Обновляем список только уникальными номерами
                    current_phones.clear()
                    current_phones.extend(known_phones)

                except Exception as e:
                    await bot.send_message(chat_id, f"Ошибка мониторинга: {e}")
                    await asyncio.sleep(5)
