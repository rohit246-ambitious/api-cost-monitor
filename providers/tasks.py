from celery import shared_task
from providers.models import Provider, UsageRecord
import random
from datetime import date


@shared_task
def fetch_usage_data():
    providers = Provider.objects.all()

    for provider in providers:
        usage = random.randint(100, 1000)
        cost = usage * 0.0001   

        UsageRecord.objects.create(
            provider=provider,
            date=date.today(),
            usage=usage,
            cost=cost    
        )
    print("usage data updated 🚀")