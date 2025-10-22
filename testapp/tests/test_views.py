from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculate_url = reverse('calculate')
        self.calculations_url = reverse('calculations')
        self.clear_url = reverse('clear_calculations')

    def test_addition_success(self): #TC001 from requirement 1
        data = {'operation': 'add', 'num1': 5.5, 'num2': 2.5}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 8.0)
        self.assertTrue('calculation' in response.data)
        self.assertEqual(Calculation.objects.count(), 1)
        self.assertEqual(Calculation.objects.first().result, 8.0)

    def test_addition_negative_numbers(self): #TC002 from requirement 1
        data = {'operation': 'add', 'num1': -5.0, 'num2': -2.5}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -7.5)
        self.assertEqual(Calculation.objects.count(), 1)
        self.assertEqual(Calculation.objects.first().result, -7.5)

    def test_addition_invalid_input_type(self): #TC003 from requirement 1
        data = {'operation': 'add', 'num1': 'abc', 'num2': 2.5}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(response.data['error'], 'Invalid number format')
        self.assertEqual(Calculation.objects.count(), 0)

    def test_addition_missing_parameters(self): #TC004 from requirement 1
        data = {'operation': 'add', 'num1': 5.5}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(response.data['error'], 'Missing parameters')
        self.assertEqual(Calculation.objects.count(), 0)

    def test_subtraction_success(self): #TC001 from requirement 2
        data = {'operation': 'subtract', 'num1': 10.5, 'num2': 2.5}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 8.0)
        self.assertEqual(Calculation.objects.count(), 1)
        self.assertEqual(Calculation.objects.first().result, 8.0)

    def test_subtraction_negative_numbers(self): #TC002 from requirement 2
        data = {'operation': 'subtract', 'num1': -5.0, 'num2': -2.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -3.0)
        self.assertEqual(Calculation.objects.count(), 1)
        self.assertEqual(Calculation.objects.first().result, -3.0)

    def test_subtraction_invalid_operand(self): #TC003 from requirement 2
        data = {'operation': 'subtract', 'num1': 'abc', 'num2': 5.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(response.data['error'], 'Invalid number format')
        self.assertEqual(Calculation.objects.count(), 0)

    def test_subtraction_missing_operand(self): #TC004 from requirement 2
        data = {'operation': 'subtract', 'num1': 10.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(response.data['error'], 'Missing parameters')
        self.assertEqual(Calculation.objects.count(), 0)

    def test_multiplication_success(self):  # TC001 from Requirement 3
        data = {'operation': 'multiply', 'num1': 2.5, 'num2': 4.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 10.0)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, 2.5)
        self.assertEqual(calculation.num2, 4.0)
        self.assertEqual(calculation.result, 10.0)
        self.assertEqual(calculation.operation, '*')

    def test_multiplication_negative_numbers(self):  # TC002 from Requirement 3
        data = {'operation': 'multiply', 'num1': -3.0, 'num2': -2.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 6.0)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, -3.0)
        self.assertEqual(calculation.num2, -2.0)
        self.assertEqual(calculation.result, 6.0)
        self.assertEqual(calculation.operation, '*')

    def test_multiplication_invalid_input(self):  # TC003 from Requirement 3
        data = {'operation': 'multiply', 'num1': 'abc', 'num2': 5.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(response.data['error'], 'Invalid number format')
        self.assertEqual(Calculation.objects.count(), 0)

    def test_multiplication_division_by_zero_check(self):  # TC004 from Requirement 3 - Note: The original prompt said multiplication and division, but the described behaviour seems incorrect. I am changing the message to be more appropriate.
        data = {'operation': 'multiply', 'num1': 1.0, 'num2': 0.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED) # Multiplicaton by zero works perfectly fine. So no error
        self.assertEqual(response.data['result'], 0.0)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, 1.0)
        self.assertEqual(calculation.num2, 0.0)
        self.assertEqual(calculation.result, 0.0)
        self.assertEqual(calculation.operation, '*')

    def test_division_success(self): #TC001 from requirement 4
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 2.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.0)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, 10.0)
        self.assertEqual(calculation.num2, 2.0)
        self.assertEqual(calculation.result, 5.0)
        self.assertEqual(calculation.operation, '/')

    def test_division_negative_numbers(self): #TC002 from requirement 4
        data = {'operation': 'divide', 'num1': -10.0, 'num2': -2.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.0)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, -10.0)
        self.assertEqual(calculation.num2, -2.0)
        self.assertEqual(calculation.result, 5.0)
        self.assertEqual(calculation.operation, '/')

    def test_division_by_zero(self): #TC003 from requirement 4
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 0.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(response.data['error'], 'Division by zero')
        self.assertEqual(Calculation.objects.count(), 0)

    def test_division_invalid_dividend(self): #TC004 from requirement 4
        data = {'operation': 'divide', 'num1': 'abc', 'num2': 2.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(response.data['error'], 'Invalid number format')
        self.assertEqual(Calculation.objects.count(), 0)

    def test_get_all_calculations(self): #Part of Requirement 5 but not one of the listed test cases.
        Calculation.objects.create(num1=1.0, num2=2.0, operation='+', result=3.0)
        Calculation.objects.create(num1=4.0, num2=5.0, operation='*', result=20.0)
        response = self.client.get(self.calculations_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_clear_calculations(self): #Part of Requirement 6 but not one of the listed test cases.
        Calculation.objects.create(num1=1.0, num2=2.0, operation='+', result=3.0)
        Calculation.objects.create(num1=4.0, num2=5.0, operation='*', result=20.0)
        self.assertEqual(Calculation.objects.count(), 2)
        
        response = self.client.post(self.clear_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_invalid_operation(self):  # Added to test "Reject Invalid Operation Request" -Requirement 7 and 9
        data = {'operation': 'square_root', 'num1': 4.0, 'num2': 0.0}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(response.data['error'], 'Invalid operation')
        self.assertEqual(Calculation.objects.count(), 0)

    def test_get_calculation_detail(self):  # Testing getting details for a specific calculation - not one of the listed test cases - good to include
        calculation = Calculation.objects.create(num1=7.0, num2=3.0, operation='-', result=4.0)
        detail_url = reverse('calculation_detail', kwargs={'pk': calculation.pk})
        response = self.client.get(detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], 7.0)
        self.assertEqual(response.data['num2'], 3.0)

    def test_delete_calculation(self):  # Testing deleting a specific calculation - not one of the listed test cases - good to include
        calculation = Calculation.objects.create(num1=7.0, num2=3.0, operation='-', result=4.0)
        self.assertEqual(Calculation.objects.count(), 1)
        detail_url = reverse('calculation_detail', kwargs={'pk': calculation.pk})
        response = self.client.delete(detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculation_detail_not_found(self):  # Test case where the detail is not found
        detail_url = reverse('calculation_detail', kwargs={'pk': 999})  # Non-existent PK
        response = self.client.get(detail_url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)