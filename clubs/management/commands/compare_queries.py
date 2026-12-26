from django.core.management.base import BaseCommand
from django.db import connection
from django.test.utils import CaptureQueriesContext
from clubs.models import EventRegistration


class Command(BaseCommand):
    help = "Compare lazy and joined loading for registration lists"

    def handle(self, *args, **options):
        def render(rows):
            return [(r.user.username, r.event.title, r.event.club.name) for r in rows]

        with CaptureQueriesContext(connection) as lazy:
            first = render(EventRegistration.objects.all())
        with CaptureQueriesContext(connection) as joined:
            second = render(EventRegistration.objects.select_related("user", "event__club"))
        assert first == second
        self.stdout.write(f"Rows: {len(first)}")
        self.stdout.write(f"Lazy queries: {len(lazy)}")
        self.stdout.write(f"Joined queries: {len(joined)}")
        if not first:
            self.stdout.write("Run seed_clubs first for a meaningful comparison.")
