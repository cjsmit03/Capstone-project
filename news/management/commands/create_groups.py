from django.contrib.auth.models import Group
from django.contrib.auth.models import Permission
from django.core.management.base import BaseCommand


class Command(BaseCommand):

    help = "Create Reader, Journalist and Editor groups"

    def handle(self, *args, **kwargs):

        reader, _ = Group.objects.get_or_create(name="Reader")
        journalist, _ = Group.objects.get_or_create(name="Journalist")
        editor, _ = Group.objects.get_or_create(name="Editor")

        reader.permissions.clear()
        journalist.permissions.clear()
        editor.permissions.clear()

        permissions = Permission.objects.all()

        for permission in permissions:

            codename = permission.codename

            if codename.startswith("view"):
                reader.permissions.add(permission)

            if (
                codename.startswith("view")
                or codename.startswith("add")
                or codename.startswith("change")
                or codename.startswith("delete")
            ):
                journalist.permissions.add(permission)

            if (
                codename.startswith("view")
                or codename.startswith("change")
                or codename.startswith("delete")
            ):
                editor.permissions.add(permission)

        self.stdout.write(self.style.SUCCESS("Groups created."))
