from django.db import models


class Transmitter(models.Model):
    transmitterSerialNumber = models.CharField(max_length=100, unique=True)
    nodeType = models.CharField(max_length=100)
    nodeSerialNumber = models.CharField(max_length=100)

    def __str__(self):
        return self.transmitterSerialNumber


class TagRead(models.Model):
    transmitter = models.ForeignKey(Transmitter, related_name="reads", on_delete=models.CASCADE)
    timeStampUTC = models.CharField(max_length=100)
    deviceUID = models.CharField(max_length=100)
    manufacturerName = models.CharField(max_length=100)
    distance = models.IntegerField(null=True, blank=True)
    batt_voltage = models.IntegerField(null=True, blank=True)
    count = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.deviceUID} ({self.transmitter.transmitterSerialNumber})"
