import httpx
from celery import shared_task
from datetime import datetime
from .models import ExchangeRate

NBU_URL = 'https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json'


def parse_nbu_date(date_str: str):
    return datetime.strptime(date_str, '%d.%m.%Y').date()


@shared_task
def fetch_rates_from_nbu():
    response = httpx.get(NBU_URL, timeout=10)
    response.raise_for_status()
    data = response.json()

    to_create = [
        ExchangeRate(
            currency=item['cc'],
            rate=item['rate'],
            date=parse_nbu_date(item['exchangedate']),
        )
        for item in data
    ]

    # масово створює записи в БД за один запит і ігнорує дублікати курсу валют
    created = ExchangeRate.objects.bulk_create(
        to_create,
        ignore_conflicts=True,
    )
    return f'Saved {len(created)} rates'