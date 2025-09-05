from django.urls import path
from .views import TransmitterDataView

urlpatterns = [
    path("api/transmitter/", TransmitterDataView.as_view(), name="transmitter-data"),
]
