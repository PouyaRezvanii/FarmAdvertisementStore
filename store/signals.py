from django.db.models.signals import pre_save
from django.dispatch import receiver

from store.models import Store

@receiver(pre_save, sender=Store)
def reject_active_ads_before_deactivate(sender, instance, **kwargs):
    if not instance.pk:
        return

    try:
        old_instance = Store.objects.get(pk=instance.pk)
    except Store.DoesNotExist:
        return

    if old_instance.is_active and not instance.is_active:
        active_ads = Store.objects.filter(status='ACCEPTED')
        if active_ads.exists():
            rejected_count = active_ads.update(status='REJECTED')


