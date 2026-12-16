from rest_framework.test import APITestCase
from rest_framework import status
# Create your tests here.

class TaskAPITest(APITestCase):
    def test_task_list_authenticated(self):
        from django.contrib.auth.models import User

        user = User.objects.create_user(
            username = 'testuser',
            password = 'testpassword123'
        ) 
        self.client.force_authenticate(user=user)
        response = self.client.get('/api/tasks/')

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

    def test_task_list_unauthenticated(self):
        response = self.client.get('/api/tasks/')

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )