from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import UserProfile
from election_analytics.models import PVCStats

@receiver(post_save, sender=UserProfile)
def create_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)

@receiver(post_save, sender=UserProfile)
def update_stats(sender, instance, **kwargs):
    state = instance.state

    stats, _ = PVCStats.objects.get_or_create(state=state)

    total = UserProfile.objects.filter(state=state).count()
    pvc = UserProfile.objects.filter(state=state, has_pvc=True).count()

    stats.total_users = total
    stats.pvc_registered = pvc
    stats.save()