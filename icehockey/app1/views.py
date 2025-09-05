from rest_framework.views import APIView
from rest_framework.response import Response
from django.utils.timezone import now
from django.utils import timezone
import json
from .serializers import TransmitterSerializer
from .models import Transmitter


class TransmitterDataView(APIView):
    def post(self, request):
        serializer = TransmitterSerializer(data=request.data)
        if serializer.is_valid():
            transmitter = serializer.save()
            transmitter_data = TransmitterSerializer(transmitter).data
            transmitter_data["allCount"] = transmitter.reads.count()
            if "nodeSerialNumber" in transmitter_data:
                del transmitter_data["nodeSerialNumber"]
            return Response({
                "states": "0",
                "message": "Success",
                "time": timezone.now().strftime("%Y-%m-%d %H:%M:%S"),
                "data": json.dumps(transmitter_data)
            })
        return Response({
            "states": "1",
            "message": "Invalid Data",
            "time": now().strftime("%Y-%m-%d %H:%M:%S"),
            "errors": serializer.errors
        })
