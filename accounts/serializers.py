from rest_framework import serializers
from .models import User

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def create(self, validated_data):
        user = User(
            username=validated_data['username'],
            email=validated_data['email'],
        )
        user.set_password(validated_data['password'])  # 🔥 IMPORTANT
        user.save()
        return user


class UserProfileSerializer(serializers.ModelSerializer):
    completed_quests = serializers.SerializerMethodField()
    total_quests = serializers.SerializerMethodField()
    stats = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            'id', 'username', 'level', 'xp', 'streak',
            'last_completed_date', 'completed_quests', 'total_quests', 'stats',
        ]
        read_only_fields = fields

    def get_completed_quests(self, obj):
        return obj.quest_set.filter(is_completed=True).count()

    def get_total_quests(self, obj):
        return obj.quest_set.count()

    def get_stats(self, obj):
        from stats.models import Stat
        stat, _ = Stat.objects.get_or_create(user=obj)
        return {
            'strength': stat.strength,
            'intelligence': stat.intelligence,
            'discipline': stat.discipline,
            'endurance': stat.endurance,
        }