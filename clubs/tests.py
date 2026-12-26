from django.test import TestCase
from django.db import IntegrityError, transaction
from clubs.models import User, Club, ClubMember, Event, EventRegistration, Inventory
from django.utils import timezone


class DatabaseCoreTests(TestCase):
    def setUp(self):
        self.user = User.objects.create(username="student")
        self.club = Club.objects.create(name="Science")
        self.event = Event.objects.create(club=self.club, title="Talk", location="A", starts_at=timezone.now(), capacity=10)

    def test_membership_unique(self):
        ClubMember.objects.create(club=self.club, user=self.user)
        with self.assertRaises(IntegrityError), transaction.atomic():
            ClubMember.objects.create(club=self.club, user=self.user)

    def test_registration_unique(self):
        EventRegistration.objects.create(event=self.event, user=self.user)
        with self.assertRaises(IntegrityError), transaction.atomic():
            EventRegistration.objects.create(event=self.event, user=self.user)

    def test_club_delete_cascades(self):
        EventRegistration.objects.create(event=self.event, user=self.user)
        self.club.delete()
        self.assertFalse(Event.objects.exists())
        self.assertFalse(EventRegistration.objects.exists())
        self.assertTrue(User.objects.filter(pk=self.user.pk).exists())

    def test_inventory_unique(self):
        Inventory.objects.create(club=self.club, name="Kit", quantity=2)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Inventory.objects.create(club=self.club, name="Kit", quantity=1)

    def test_eager_loading(self):
        EventRegistration.objects.create(event=self.event, user=self.user)
        with self.assertNumQueries(1):
            rows = list(EventRegistration.objects.select_related("event__club", "user"))
            for row in rows:
                _ = row.event.club.name, row.user.username
