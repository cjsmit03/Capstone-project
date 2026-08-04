from django.contrib.auth.models import Group
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import CustomUser


@receiver(post_save, sender=CustomUser)
def assign_group(sender, instance, created, **kwargs):
    """
    Assign newly created users to the appropriate permission group
    based on their role.
    """

    if not created:
        return

    instance.groups.clear()

    if instance.role == "reader":
        group, _ = Group.objects.get_or_create(
            name="Reader"
        )

    elif instance.role == "journalist":
        group, _ = Group.objects.get_or_create(
            name="Journalist"
        )

    else:
        group, _ = Group.objects.get_or_create(
            name="Editor"
        )

    instance.groups.add(group)
