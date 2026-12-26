from datetime import timedelta
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone
from clubs.models import User, Club, ClubMember, Event, EventRegistration, Inventory, Announcement


class Command(BaseCommand):
    help = "Create repeatable fictional campus data"

    @transaction.atomic
    def handle(self, *args, **options):
        users = {}
        for username, role in [("demo_admin", User.Role.ADMIN), ("demo_leader", User.Role.LEADER), ("demo_student", User.Role.STUDENT), ("demo_student2", User.Role.STUDENT)]:
            user, created = User.objects.get_or_create(username=username, defaults={"role": role})
            if created:
                user.set_unusable_password()
                user.save(update_fields=["password"])
            users[username] = user
        club, _ = Club.objects.get_or_create(name="Campus Robotics Club", defaults={"description": "Student robotics activities"})
        second, _ = Club.objects.get_or_create(name="Photography Club", defaults={"description": "Campus photography"})
        ClubMember.objects.get_or_create(club=club, user=users["demo_leader"], defaults={"position": "leader"})
        ClubMember.objects.get_or_create(club=club, user=users["demo_student"])
        ClubMember.objects.get_or_create(club=second, user=users["demo_student"])
        event, _ = Event.objects.get_or_create(club=club, title="Robotics Workshop", defaults={"location": "Lab A", "starts_at": timezone.now() + timedelta(days=14), "capacity": 30, "status": "open"})
        EventRegistration.objects.get_or_create(event=event, user=users["demo_student"])
        EventRegistration.objects.get_or_create(event=event, user=users["demo_student2"])
        Inventory.objects.get_or_create(club=club, name="Arduino Kit", defaults={"quantity": 12})
        Announcement.objects.get_or_create(club=club, title="Workshop Notice", defaults={"body": "Bring your laptop.", "published_at": timezone.now()})
        self.stdout.write("Fictional data ready. Seed accounts have no usable passwords.")
