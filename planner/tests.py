from datetime import date, timedelta

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import resolve

from planner.forms import ItineraryForm
from planner.models import Itinerary


class ItineraryModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="testtraveler",
            password="TestPass123!",
        )

    def test_duration_includes_start_and_end_dates(self):
        itinerary = Itinerary.objects.create(
            user=self.user,
            title="Weekend Trip",
            destination="Mysuru",
            start_date=date(2027, 1, 10),
            end_date=date(2027, 1, 12),
            budget="moderate",
            trip_type="cultural",
            travelers=2,
        )

        self.assertEqual(itinerary.duration(), 3)

    def test_total_travelers_includes_children(self):
        itinerary = Itinerary.objects.create(
            user=self.user,
            title="Family Trip",
            destination="Ooty",
            start_date=date(2027, 1, 10),
            end_date=date(2027, 1, 12),
            budget="budget",
            trip_type="family",
            travelers=2,
            children_count=2,
        )

        self.assertEqual(itinerary.total_travelers(), 4)


class ItineraryFormTests(TestCase):
    def valid_form_data(self):
        start = date.today() + timedelta(days=10)
        return {
            "title": "Test Holiday",
            "destination": "Mysuru",
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=1)).isoformat(),
            "budget": "moderate",
            "trip_type": "cultural",
            "travelers": 2,
            "children_count": 0,
            "activity_preferences": [],
            "special_requirements": "",
        }

    def test_accepts_valid_two_day_trip(self):
        form = ItineraryForm(data=self.valid_form_data())

        self.assertTrue(form.is_valid(), form.errors.as_json())

    def test_rejects_end_date_before_start_date(self):
        data = self.valid_form_data()
        data["end_date"] = (date.today() + timedelta(days=9)).isoformat()
        form = ItineraryForm(data=data)

        self.assertFalse(form.is_valid())
        self.assertIn(
            "End date cannot be before start date.",
            form.non_field_errors(),
        )

    def test_rejects_trip_longer_than_thirty_days(self):
        data = self.valid_form_data()
        start = date.fromisoformat(data["start_date"])
        data["end_date"] = (start + timedelta(days=31)).isoformat()
        form = ItineraryForm(data=data)

        self.assertFalse(form.is_valid())
        self.assertIn(
            "Itinerary cannot exceed 30 days.",
            form.non_field_errors(),
        )


class AuthenticationRouteTests(TestCase):
    def test_login_route_is_available_at_root_login_path(self):
        match = resolve("/login/")

        self.assertEqual(match.url_name, "login")
