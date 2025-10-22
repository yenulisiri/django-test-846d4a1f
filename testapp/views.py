from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer

class CalculatorAPIView(APIView):
    def post(self, request):
        operation = request.data.get('operation')
        num1 = request.data.get('num1')
        num2 = request.data.get('num2')

        if not all([operation, num1, num2]):
            return Response({"error": "Missing parameters"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            num1 = float(num1)
            num2 = float(num2)
        except ValueError:
            return Response({"error": "Invalid number format"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            if operation == 'add':
                result = num1 + num2
                op_str = '+'
            elif operation == 'subtract':
                result = num1 - num2
                op_str = '-'
            elif operation == 'multiply':
                result = num1 * num2
                op_str = '*'
            elif operation == 'divide':
                if num2 == 0:
                    return Response({"error": "Division by zero"}, status=status.HTTP_400_BAD_REQUEST)
                result = num1 / num2
                op_str = '/'
            else:
                return Response({"error": "Invalid operation"}, status=status.HTTP_400_BAD_REQUEST)

            calculation_data = {
                'num1': num1,
                'num2': num2,
                'operation': op_str,
                'result': result
            }

            serializer = CalculationSerializer(data=calculation_data)
            if serializer.is_valid():
                serializer.save()
                return Response({"result": result, "calculation": serializer.data}, status=status.HTTP_201_CREATED)
            else:
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def get(self, request):
        calculations = Calculation.objects.all()
        serializer = CalculationSerializer(calculations, many=True)
        return Response(serializer.data)

class CalculationDetailAPIView(APIView):
    def get_object(self, pk):
        try:
            return Calculation.objects.get(pk=pk)
        except Calculation.DoesNotExist:
            return None

    def get(self, request, pk):
        calculation = self.get_object(pk)
        if calculation:
            serializer = CalculationSerializer(calculation)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        calculation = self.get_object(pk)
        if calculation:
            calculation.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)

class ClearCalculationsAPIView(APIView):
    def post(self, request):
        Calculation.objects.all().delete()
        return Response({"message": "All calculations cleared successfully."}, status=status.HTTP_200_OK)