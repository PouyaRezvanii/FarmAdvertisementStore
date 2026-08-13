from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver

from advertisement.models import Advertisement, AdvertisementStatusChoices
from advertisement.tasks import send_advertisement_accepted_message

@receiver(pre_save, sender=Advertisement)
def store_advertisement_old_status(sender, instance, **kwargs):
    if instance.pk:
        old_instance = Advertisement.objects.get(pk=instance.pk)
        instance._advertisement_old_status = old_instance.status

    else:
        instance._old_status = None

@receiver(post_save, sender=Advertisement)
def check_advertisement_status_changed(sender, instance, created, **kwargs):
    if created:
        return

    old_status = getattr(instance, '_advertisement_old_status', None)

    if old_status is None:
        return

    if (old_status != AdvertisementStatusChoices.ACCEPTED and
            instance.status == AdvertisementStatusChoices.ACCEPTED):
        send_advertisement_accepted_message.delay(instance.id)