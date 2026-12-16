from rest_framework import serializers
from .models import Task
from django.contrib.auth.models import User

class TaskSerializer(serializers.ModelSerializer):
    def validate_title(self, value):
        if not value.strip():
            raise serializers.ValidationError(
                "Task title cannot be empty or contain only spaces."
            )
        return value

    def validate(self, data):
        category = data.get('category')
        priority = data.get('priority')
        if priority == 'high' and category == 'personal':
            raise serializers.ValidationError(
                "High priority tasks cannot have personal category."
            )
        return data

    class Meta:
        model = Task
        fields = "__all__"
        read_only_fields = ['owner']


class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email', 'password']
        extra_kwargs ={
            'password': {'write_only': True}
        }

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user