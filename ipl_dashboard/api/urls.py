from django.urls import path
from .views import MatchesPerYearView, TeamWinsView, ExtraRunsView

urlpatterns = [
    path('matches-per-year/', MatchesPerYearView.as_view(), name='matches-per-year'),
    path('team-wins/', TeamWinsView.as_view(), name='team-wins'),
    path('extra-runs/', ExtraRunsView.as_view(), name='extra-runs'),
]