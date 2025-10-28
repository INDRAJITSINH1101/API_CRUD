from rest_framework import serializers
from .models import Person
from rest_framework.exceptions import ValidationError

class PersonSerializer(serializers.ModelSerializer):

    class Meta:
        model = Person
        fields = '__all__'

    def validate_age(self, value):
        if value < 0 or value > 120:
            raise serializers.ValidationError("Age must be between 0 and 120.")
        return value

    def validate_mobile_no(self, value):
        if not value.isdigit():
            raise serializers.ValidationError("Mobile number must contain digits only.")
        if len(value) != 10: 
            raise serializers.ValidationError("Mobile number length must be 10 Digits.")
        return value
    
    def validate_profile_image(self, value):
        if value:
            extension = value.name.split('.')[-1].lower()
            
            if extension not in ['jpg', 'png', 'jpeg']:
                raise ValidationError("Unsupported file format. Only JPG and PNG images are allowed.")
        return value
