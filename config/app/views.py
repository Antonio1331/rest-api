from rest_framework import status
from rest_framework.views import APIView
from rest_framework.request import Request
from rest_framework.response import Response

from .models import Manufacturer, Car
from .serializers import ManufacturerSerializer, CarSerializer


class ManufacturerAPIView(APIView):
    def get(self, request: Request, pk: int = None):
        if not pk:
            manufacturers = Manufacturer.objects.all()
            serializer = ManufacturerSerializer(manufacturers, many=True)
            return Response(serializer.data)
        else:
            try:
                manufacturer = Manufacturer.objects.get(pk=pk)
                serializer = ManufacturerSerializer(manufacturer)
                return Response(serializer.data)
            except Manufacturer.DoesNotExist:
                return Response({"message": "Manufacturer not found"}, status=status.HTTP_404_NOT_FOUND)

    def post(self, request: Request, pk: int = None):
        if pk:
            return Response({"message": "Method POST not allowed with ID"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
        serializer = ManufacturerSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        manufacturer = serializer.save()
        return Response(ManufacturerSerializer(manufacturer).data, status=status.HTTP_201_CREATED)

    def put(self, request: Request, pk: int = None):
        if not pk:
            return Response({"message": f"Method {request.method} not allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
        try:
            manufacturer = Manufacturer.objects.get(pk=pk)
        except Manufacturer.DoesNotExist:
            return Response({"message": "Manufacturer not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = ManufacturerSerializer(instance=manufacturer, data=request.data, partial=request.method == 'PATCH')
        serializer.is_valid(raise_exception=True)
        manufacturer = serializer.save()
        return Response(ManufacturerSerializer(manufacturer).data)

    def patch(self, request: Request, pk: int = None):
        return self.put(request, pk)

    def delete(self, request: Request, pk: int = None):
        if not pk:
            return Response({"message": "Method DELETE not allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
        try:
            manufacturer = Manufacturer.objects.get(pk=pk)
        except Manufacturer.DoesNotExist:
            return Response({"message": "Manufacturer not found"}, status=status.HTTP_404_NOT_FOUND)
        manufacturer.delete()
        return Response({"message": "Manufacturer deleted successfully!"}, status=status.HTTP_204_NO_CONTENT)


class CarAPIView(APIView):
    def get(self, request: Request, pk: int = None):
        if not pk:
            cars = Car.objects.all()
            serializer = CarSerializer(cars, many=True)
            return Response(serializer.data)
        else:
            try:
                car = Car.objects.get(pk=pk)
                serializer = CarSerializer(car)
                return Response(serializer.data)
            except Car.DoesNotExist:
                return Response({"message": "Car not found"}, status=status.HTTP_404_NOT_FOUND)

    def post(self, request: Request, pk: int = None):
        if pk:
            return Response({"message": "Method POST not allowed with ID"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
        serializer = CarSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        car = serializer.save()
        return Response(CarSerializer(car).data, status=status.HTTP_201_CREATED)

    def put(self, request: Request, pk: int = None):
        if not pk:
            return Response({"message": f"Method {request.method} not allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
        try:
            car = Car.objects.get(pk=pk)
        except Car.DoesNotExist:
            return Response({"message": "Car not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = CarSerializer(instance=car, data=request.data, partial=request.method == 'PATCH')
        serializer.is_valid(raise_exception=True)
        car = serializer.save()
        return Response(CarSerializer(car).data)

    def patch(self, request: Request, pk: int = None):
        return self.put(request, pk)

    def delete(self, request: Request, pk: int = None):
        if not pk:
            return Response({"message": "Method DELETE not allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
        try:
            car = Car.objects.get(pk=pk)
        except Car.DoesNotExist:
            return Response({"message": "Car not found"}, status=status.HTTP_404_NOT_FOUND)
        car.delete()
        return Response({"message": "Car deleted successfully!"}, status=status.HTTP_204_NO_CONTENT)
