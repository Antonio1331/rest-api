from django.core.validators import MinValueValidator
from rest_framework import serializers
from .models import Manufacturer, Car


class ManufacturerSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=100)
    country = serializers.CharField(max_length=100)
    founded_year = serializers.IntegerField(validators=[MinValueValidator(1800)])
    ceo = serializers.CharField(max_length=100)
    headquarters = serializers.CharField(max_length=150)

    def create(self, validated_data):
        return Manufacturer.objects.create(**validated_data)

    def update(self, instance, validated_data):
        for key, value in validated_data.items():
            setattr(instance, key, value)
        instance.save()
        return instance

    def delete(self, instance):
        instance.delete()
        return instance


class CarSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    manufacturer_id = serializers.IntegerField()
    model_name = serializers.CharField(max_length=100)
    year = serializers.IntegerField(validators=[MinValueValidator(1886)])
    engine_type = serializers.CharField(max_length=100)
    horsepower = serializers.IntegerField(validators=[MinValueValidator(1)])
    color = serializers.CharField(max_length=50)
    price = serializers.DecimalField(max_digits=12, decimal_places=2)
    fuel_type = serializers.CharField(max_length=50)
    transmission = serializers.CharField(max_length=50)
    seats = serializers.IntegerField(validators=[MinValueValidator(1)])

    def create(self, validated_data):
        return Car.objects.create(**validated_data)

    def update(self, instance, validated_data):
        for key, value in validated_data.items():
            setattr(instance, key, value)
        instance.save()
        return instance

    def delete(self, instance):
        instance.delete()
        return instance
