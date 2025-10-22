from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_model_creation(self):
        calculation = Calculation.objects.create(
            num1=5.5,
            num2=2.5,
            operation='+',
            result=8.0
        )
        self.assertEqual(calculation.num1, 5.5)
        self.assertEqual(calculation.num2, 2.5)
        self.assertEqual(calculation.operation, '+')
        self.assertEqual(calculation.result, 8.0)
        self.assertIsNotNone(calculation.timestamp)
        self.assertEqual(str(calculation), "5.5 + 2.5 = 8.0")
        
    def test_model_validation(self):
        calculation = Calculation(num1=1.0, num2=2.0, operation='+', result=3.0)
        try:
            calculation.full_clean() # trigger validation
        except ValidationError as e:
            self.fail("ValidationError unexpectedly raised: {}".format(e))

    def test_operation_string_representation(self):
        calculation = Calculation.objects.create(
            num1=10.0,
            num2=5.0,
            operation='-',
            result=5.0
        )
        self.assertEqual(str(calculation), "10.0 - 5.0 = 5.0")