from datetime import timedelta
from decimal import Decimal

from django.utils import timezone
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import ExchangeRate
from .serializers import ConvertRequestSerializer, ExchangeRateSerializer
from .tasks import fetch_rates_from_nbu


class LatestRatesView(generics.ListAPIView):
    """GET /api/rates/latest/"""
    serializer_class = ExchangeRateSerializer

    def get_queryset(self):
        latest_date = (
            ExchangeRate.objects.values_list('date', flat=True)
            .order_by('-date')
            .first()
        )
        if not latest_date:
            return ExchangeRate.objects.none()
        return ExchangeRate.objects.filter(date=latest_date)

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response({
            'date': queryset.first().date,
            'rates': serializer.data
        })


class RateHistoryView(generics.ListAPIView):
    """GET /api/rates/history/?currency=USD&days=30"""
    serializer_class = ExchangeRateSerializer

    def get_queryset(self):
        self.currency = self.request.query_params.get('currency', 'USD').upper()
        self.days = int(self.request.query_params.get('days', 30))
        since = timezone.localdate() - timedelta(days=self.days)
        return ExchangeRate.objects.filter(
            currency=self.currency,
            date__gte=since,
        ).order_by('date')

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response({
            'currency': self.currency,
            'days': self.days,
            'rates': serializer.data
        })


class ConvertView(generics.GenericAPIView):
    """POST /api/rates/convert/"""
    serializer_class = ConvertRequestSerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        amount = serializer.validated_data['amount']
        from_cur = serializer.validated_data['from_currency'].upper()
        to_cur = serializer.validated_data['to_currency'].upper()

        def get_rate(currency):
            """Returns rate for currency"""
            # 1 UAH = 1 UAH
            if currency == 'UAH':
                return Decimal('1')

            # Checking if the rate is in database
            obj = ExchangeRate.objects.filter(currency=currency).order_by('-date').first()
            if not obj:
                raise ValueError(f'No rate for {currency}')
            return obj.rate

        try:
            from_rate = get_rate(from_cur)
            to_rate = get_rate(to_cur)
        except ValueError as e:
            # якщо валюта не знайдена в БД - одразу повертаємо помилку
            return Response({'detail': str(e)}, status=status.HTTP_400_BAD_REQUEST)

        result = amount * from_rate / to_rate
        cross_rate = from_rate / to_rate

        return Response({
            'amount': amount,
            'from_currency': from_cur,
            'to_currency': to_cur,
            'result': round(result, 4),
            'rate': round(cross_rate, 6),
        })


class RefreshRatesView(APIView):
    """POST /api/rates/refresh/ — тільки для dev"""

    def post(self, request):
        result = fetch_rates_from_nbu.delay()
        return Response({'task_id': result.id, 'status': 'queued'})