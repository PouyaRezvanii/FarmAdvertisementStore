from celery import shared_task
from django.utils import timezone
from advertisement.models import Advertisement, AdvertisementStatusChoices
from djangoproject import settings


@shared_task
def expire_old_advertisements():
    now = timezone.now()

    expired_ads = Advertisement.objects.filter(
        created_at__lte=now,
        expired_at__isnull=False,
        expired_at__lt=now,
        status__in=[AdvertisementStatusChoices.ACCEPTED]
    )

    count = expired_ads.update(status=AdvertisementStatusChoices.EXPIRED)

    return count
