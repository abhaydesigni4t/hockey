from rest_framework import serializers
from .models import Transmitter, TagRead


class TagReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = TagRead
        fields = ["timeStampUTC", "deviceUID", "manufacturerName", "distance", "batt_voltage", "count"]


class TransmitterSerializer(serializers.ModelSerializer):
    reads = TagReadSerializer(many=True)

    class Meta:
        model = Transmitter
        fields = ["transmitterSerialNumber", "nodeType", "nodeSerialNumber", "reads"]

    def create(self, validated_data):
        reads_data = validated_data.pop("reads", [])
        transmitter, _ = Transmitter.objects.update_or_create(
            transmitterSerialNumber=validated_data["transmitterSerialNumber"],
            defaults={
                "nodeType": validated_data["nodeType"],
                "nodeSerialNumber": validated_data["nodeSerialNumber"],
            },
        )

        for read in reads_data:
            TagRead.objects.create(transmitter=transmitter, **read)

        return transmitter
