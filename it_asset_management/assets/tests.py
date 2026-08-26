from django.test import TestCase, Client
from django.urls import reverse
from .models import Hardware, Server, ServiceRequest

class HardwareModelTest(TestCase):
    def setUp(self):
        self.hardware = Hardware.objects.create(name='Dell XPS', serial_number='12345ABC')

    def test_string_representation(self):
        self.assertEqual(str(self.hardware), 'Dell XPS (12345ABC)')

    def test_default_status(self):
        self.assertEqual(self.hardware.status, 'Active')

class ServerModelTest(TestCase):
    def setUp(self):
        self.server = Server.objects.create(hostname='prod-db-01', ip_address='192.168.1.100', os='Ubuntu 22.04')

    def test_string_representation(self):
        self.assertEqual(str(self.server), 'prod-db-01 (192.168.1.100)')

class ServiceRequestModelTest(TestCase):
    def setUp(self):
        self.request = ServiceRequest.objects.create(requester='John Doe', issue_description='My mouse is broken')

    def test_string_representation(self):
        self.assertEqual(str(self.request), 'Request by John Doe - Open')

    def test_default_status(self):
        self.assertEqual(self.request.status, 'Open')

class ViewsTest(TestCase):
    def setUp(self):
        self.client = Client()

    def test_dashboard_view(self):
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'assets/dashboard.html')

    def test_reports_view(self):
        response = self.client.get(reverse('reports'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'assets/reports.html')

    def test_service_request_view_get(self):
        response = self.client.get(reverse('service_request'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'assets/service_request.html')

    def test_service_request_view_post(self):
        response = self.client.post(reverse('service_request'), {
            'requester': 'Jane Doe',
            'issue_description': 'Need new monitor'
        })
        self.assertEqual(response.status_code, 302) # Redirect to dashboard
        self.assertEqual(ServiceRequest.objects.count(), 1)
        self.assertEqual(ServiceRequest.objects.first().requester, 'Jane Doe')
