from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated

from trips.models import Destination
from .aggregator import get_destination_details


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def destination_details(request, destination_id):
    destination = get_object_or_404(
        Destination,
        id=destination_id,
        trip__participants=request.user,
    )

    try:
        data = get_destination_details(destination)
        return JsonResponse(data, status=200)

    except Exception:
        return JsonResponse(
            {"error": "Impossible de récupérer les informations de la destination."},
            status=500,
        )
