from django.contrib.auth.models import User
from django.db import transaction
from rest_framework import serializers

from .models import PatientProfile, TherapistProfile, GenderChoice

class PatientRegisterSerializer(serializers.ModelSerializer):
  username = serializers.CharField(max_length=100, required=True)
  email = serializers.EmailField(required=True)
  password = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})
  password_confirm = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})

  first_name = serializers.CharField(max_length=100, required=True)
  last_name = serializers.CharField(max_length=100, required=True)
  phone_number = serializers.CharField(max_length=15, required=True)
  address = serializers.CharField(max_length=255, required=True)
  date_of_birth = serializers.DateField(required=True)
  gender = serializers.ChoiceField(choices=GenderChoice.choices, required=False, allow_blank=True)

  def validate(self, attrs):
    if attrs['password'] != attrs['password_confirm']:
      raise serializers.ValidationError({"password": "Password fields didn't match."})
    
    email = attrs.get('email').lower().strip()
    username = attrs.get('username').lower().strip()

    if User.objects.filter(email_iexact=email).exists():
      raise serializers.ValidationError({"email": "Email address already in use."})
    if User.objects.filter(username=username).exists():
      raise serializers.ValidationError({"username": "Username already in use."})

      attrs['email'] = email
      attrs['username'] = username

    return attrs

  def create(self, validated_data):
    validated_data.pop('password_confirm')
    password = validated_data.pop('password')
    username = validated_data.pop('username')
    email = validated_data.pop('email')

    profile_data = validated_data
    with transaction.atomic():
      user = User.objects.create(
        username=username,
        email=email,
        password=password
      )
      PatientProfile.objects.create(
        user=user,
        email_address=email,
        **profile_data
      )
      return user
