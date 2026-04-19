from rest_framework import serializers
from .models import ExchangeRate


class ExchangeRateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExchangeRate
        fields = ['currency', 'rate', 'date']


class ConvertRequestSerializer(serializers.Serializer):
    amount = serializers.DecimalField(max_digits=20, decimal_places=4)
    from_currency = serializers.CharField(max_length=3)
    to_currency = serializers.CharField(max_length=3)
