from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Quest
from .serializers import QuestSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils.timezone import now
from accounts.models import User
from stats.models import Stat


def _recompute_stats(user):
    """Recompute and persist the Stat row from completed quests."""
    stat, _ = Stat.objects.get_or_create(user=user)
    quests = Quest.objects.filter(user=user, is_completed=True)
    cat_xp = {}
    for q in quests:
        cat = (q.category or 'other').lower()
        cat_xp[cat] = cat_xp.get(cat, 0) + q.xp_reward

    stat.strength = min(cat_xp.get('fitness', 0), 100)
    stat.intelligence = min(cat_xp.get('study', 0) + cat_xp.get('coding', 0), 100)
    stat.discipline = min(cat_xp.get('work', 0) + cat_xp.get('personal', 0), 100)
    stat.endurance = min(user.streak * 10, 100)
    stat.save()
    return stat


class QuestViewSet(viewsets.ModelViewSet):
    serializer_class = QuestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Quest.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['post'])
    def complete(self, request, pk=None):
        quest = self.get_object()
        user = request.user

        if not quest.is_completed:
            # --- Complete ---
            quest.is_completed = True
            quest.completed_at = now()
            quest.save()

            user.xp += quest.xp_reward

            # Level up
            while user.xp >= user.level * 100:
                user.level += 1

            # Streak logic
            today = now().date()
            if user.last_completed_date:
                delta = (today - user.last_completed_date).days
                if delta == 1:
                    user.streak += 1
                elif delta > 1:
                    user.streak = 1
            else:
                user.streak = 1

            user.last_completed_date = today
            user.save()

            _recompute_stats(user)

            return Response({'status': 'completed', 'is_completed': True})
        else:
            # --- Uncomplete ---
            quest.is_completed = False
            quest.completed_at = None
            quest.save()

            user.xp = max(user.xp - quest.xp_reward, 0)

            # Level down if needed
            while user.level > 1 and user.xp < (user.level - 1) * 100:
                user.level -= 1

            user.save()

            _recompute_stats(user)

            return Response({'status': 'uncompleted', 'is_completed': False})