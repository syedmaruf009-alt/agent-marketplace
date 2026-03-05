from django.urls import path
from . import views

urlpatterns = [
    path('register', views.register_agent),  # Register a new agent
    path('list', views.list_agents),  # List all registered agents
    path('search', views.search_agents),  # Search agents by capability
    path('orchestrate', views.orchestrate),  # Route task to the appropriate agent (Orchestrator)
]