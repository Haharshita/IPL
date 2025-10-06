from django.db.models import Count, Sum
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Match, Delivery
from .serializers import MatchSerializer, DeliverySerializer

class MatchesPerYearView(APIView):
    def get(self, request):
        matches_per_year = Match.objects.values('season').annotate(
            count=Count('id')).order_by('season')
        return Response(matches_per_year)

class TeamWinsView(APIView):
    def get(self, request):
        team_wins = Match.objects.values('winner', 'season').annotate(
            wins=Count('id')).order_by('season', 'winner')
        return Response(team_wins)

class ExtraRunsView(APIView):
    def get(self, request):
        year = request.query_params.get('year', None)
        if not year:
            return Response({"error": "Year parameter is required"}, status=400)

        try:
            year = int(year)
        except ValueError:
            return Response({"error": "Invalid year format"}, status=400)

        matches = Match.objects.filter(season=year).values_list('id', flat=True)
        extra_runs = Delivery.objects.filter(match_id__in=matches).values(
            'bowling_team').annotate(extra_runs=Sum('extra_runs')).order_by('-extra_runs')
        return Response(extra_runs)
