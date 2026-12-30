from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import SpaceIncident
from .serializers import IncidentSerializer
from .services import matches, wikipedia

def pack(items):
    return IncidentSerializer(items, many=True).data

@api_view(["GET"])
def incidents(request):
    qs = SpaceIncident.objects.all()
    year = request.GET.get("year")
    if year:
        if not (year.isdigit() and 1900 <= int(year) <= 2100):
            return Response({"error": "year must be 1900-2100"}, status=400)
        qs = qs.filter(date__year=int(year))
    return Response(pack(qs))

@api_view(["GET"])
def incident(request, pk):
    return Response(IncidentSerializer(get_object_or_404(SpaceIncident, pk=pk)).data)

@api_view(["GET"])
def achievements(request):
    return Response(pack(SpaceIncident.objects.exclude(achievement="")))

@api_view(["GET"])
def search(request):
    q = request.GET.get("q", "").strip()[:80]
    if not q:
        return Response({"error": "Type something to search"}, status=400)
    local = matches(q, list(SpaceIncident.objects.all()))
    external, message = [], ""
    if not local:
        try:
            external = wikipedia(q)
            message = "Not in the archive. Wikipedia matches (not verified):" if external else "No matching result found."
        except Exception:
            message = "Not in the archive, and external search is unavailable."
    return Response({"results": pack(local), "external": external, "message": message})

@api_view(["GET"])
def compare(request):
    ids = [request.GET.get("first", ""), request.GET.get("second", "")]
    if not all(i.isdigit() for i in ids):
        return Response({"error": "first and second must be ids"}, status=400)
    return Response(pack([get_object_or_404(SpaceIncident, pk=i) for i in ids]))
