from rest_framework import serializers
from . models import Student

# Validator
def start_with_r(value):
    if value[0].lower() != 'r':
        raise serializers.ValidationError("Name should start with R")

class StudentSerializer(serializers.Serializer):
    # id = serializers.IntegerField()
    name =serializers.CharField(max_length=200, validators=[start_with_r])
    roll =serializers.IntegerField()
    city =serializers.CharField(max_length=200)

    

    def create(self, validated_data):
        return Student.objects.create(**validated_data)

    def update(self, instance, validated_data):
        print(instance.name)
        instance.name = validated_data.get('name', instance.name)
        print(instance.name)
        instance.roll = validated_data.get('roll', instance.roll)
        instance.city = validated_data.get('city', instance.city)
        instance.save()
        return instance

    # Field Level Validation
    def validate_roll(self, value):
        if value >= 200:
            raise serializers.ValidationError("Seat Full")
        return value

    # Object Level Validation
    def validate(self, data):
        nm = data.get('name')
        ct = data.get('city')
        if nm.lower() == 'monty' and ct.lower() != 'canada':
            raise serializers.ValidationError("City must be Canada")
        return data
    

