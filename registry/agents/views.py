from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Agent
from .serializers import AgentSerializer
from .orchestrator import route_task

# Orchestrator to route tasks to the correct agent
@api_view(['POST'])
def orchestrate(request):
    capability = request.data.get("capability")
    input_text = request.data.get("input")

    if not capability or not input_text:
        return Response({
            "status": "error",
            "result": None,
            "error": "Missing 'capability' or 'input'"
        })

    # Call the task routing function to find the right agent and send the task
    result = route_task(capability, input_text)

    # Return the result of the task (response from the agent)
    return Response(result)

# Register a new agent in the registry
@api_view(['POST'])
def register_agent(request):
    # Use the AgentSerializer to validate and save the agent data
    serializer = AgentSerializer(data=request.data)

    if serializer.is_valid():
        # Save the agent data to the database
        serializer.save()
        return Response({"message": "Agent registered successfully"})
    else:
        return Response(serializer.errors, status=400)

# List all registered agents
@api_view(['GET'])
def list_agents(request):
    # Get all agents from the database
    agents = Agent.objects.all()

    # Serialize the agent data
    serializer = AgentSerializer(agents, many=True)

    # Return the serialized agent data
    return Response(serializer.data)

# Search for agents by capability
@api_view(['GET'])
def search_agents(request):
    capability = request.GET.get("capability")

    if not capability:
        return Response({
            "status": "error",
            "result": None,
            "error": "Missing 'capability' query parameter"
        })

    # Search for agents with the specified capability
    agents = Agent.objects.filter(capabilities__contains=[capability])

    # Serialize and return the list of matching agents
    serializer = AgentSerializer(agents, many=True)
    return Response(serializer.data)