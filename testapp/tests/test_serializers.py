from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculation_data = {
            'num1': 5.5,
            'num2': 2.5,
            'operation': '+',
            'result': 8.0
        }
        self.calculation = Calculation.objects.create(
            num1=5.5,
            num2=2.5,
            operation='+',
            result=8.0
        )

    def test_serializer_valid_data(self):
        serializer = CalculationSerializer(data=self.calculation_data)
        self.assertTrue(serializer.is_valid())
        
        validated_data = serializer.validated_data
        self.assertEqual(validated_data['num1'], 5.5)
        self.assertEqual(validated_data['num2'], 2.5)
        self.assertEqual(validated_data['operation'], '+')
        self.assertEqual(validated_data['result'], 8.0)

    def test_serializer_invalid_data(self):
        invalid_data = {
            'num1': 'abc',
            'num2': 2.5,
            'operation': '+',
            'result': 8.0
        }
        serializer = CalculationSerializer(data=invalid_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num1', serializer.errors)

    def test_serializer_representation(self):
        serializer = CalculationSerializer(self.calculation)
        expected_data = {
            'id': self.calculation.id,
            'num1': 5.5,
            'num2': 2.5,
            'operation': '+',
            'result': 8.0,
            'timestamp': serializer.data['timestamp']  # Can't predict exact timestamp
        }
        self.assertEqual(serializer.data, expected_data)