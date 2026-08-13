from celery import shared_task
from django.utils import timezone
from advertisement.models import Advertisement, AdvertisementStatusChoices
from sms.models import SMSMessage, SMSStatusChoices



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

@shared_task
def send_advertisement_accepted_message(ad_id):
    advertisement = Advertisement.objects.select_related('store__user').get(id=ad_id)
    user = advertisement.store.user
    phone = advertisement.store.phone
    message_text = f"Your advertisement with id='{advertisement.id}' is now accepted."

    SMSMessage.objects.create(
        user=user,
        title=advertisement.title,
        message=message_text,
        phone=phone,
        status=SMSStatusChoices.SENT
    )

    return f"Message sent successfully for ad {advertisement.id} to {phone}"