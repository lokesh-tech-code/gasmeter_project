from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Sum
from .models import Condominio, Torre, Apartamento, Pessoa, Hidrometro, Leitura
from .serializers import (CondominioSerializer, TorreSerializer, ApartamentoSerializer,
                          PessoaSerializer, HidrometroSerializer, LeituraSerializer)

class CondominioViewSet(viewsets.ModelViewSet):
    queryset = Condominio.objects.all()
    serializer_class = CondominioSerializer

class TorreViewSet(viewsets.ModelViewSet):
    queryset = Torre.objects.all()
    serializer_class = TorreSerializer

class ApartamentoViewSet(viewsets.ModelViewSet):
    queryset = Apartamento.objects.all()
    serializer_class = ApartamentoSerializer

class PessoaViewSet(viewsets.ModelViewSet):
    queryset = Pessoa.objects.all()
    serializer_class = PessoaSerializer

class HidrometroViewSet(viewsets.ModelViewSet):
    queryset = Hidrometro.objects.all()
    serializer_class = HidrometroSerializer

class LeituraViewSet(viewsets.ModelViewSet):
    queryset = Leitura.objects.all()
    serializer_class = LeituraSerializer
    filter_backends = [filters.SearchFilter]

    def get_queryset(self):
        qs = super().get_queryset()
        apt = self.request.query_params.get('apartamento')
        torre = self.request.query_params.get('torre')
        cond = self.request.query_params.get('condominio')
        date_from = self.request.query_params.get('from')
        date_to = self.request.query_params.get('to')

        if apt:
            qs = qs.filter(hidrometro__apartamento__id=apt)
        if torre:
            qs = qs.filter(hidrometro__apartamento__torre__id=torre)
        if cond:
            qs = qs.filter(hidrometro__apartamento__torre__condominio__id=cond)
        if date_from:
            qs = qs.filter(data_leitura__gte=date_from)
        if date_to:
            qs = qs.filter(data_leitura__lte=date_to)
        return qs

    @action(detail=False, methods=['get'])
    def consumo_apartamento(self, request):
        apt = request.query_params.get('apartamento')
        date_from = request.query_params.get('from')
        date_to = request.query_params.get('to')
        qs = self.get_queryset().filter(hidrometro__apartamento__id=apt)
        total = qs.aggregate(total=Sum('valor_m3'))['total'] or 0
        return Response({'apartamento': apt, 'total_m3': total})

    @action(detail=False, methods=['get'])
    def consumo_torre(self, request):
        torre = request.query_params.get('torre')
        qs = self.get_queryset().filter(hidrometro__apartamento__torre__id=torre)
        total = qs.aggregate(total=Sum('valor_m3'))['total'] or 0
        return Response({'torre': torre, 'total_m3': total})

    @action(detail=False, methods=['get'])
    def consumo_condominio(self, request):
        cond = request.query_params.get('condominio')
        qs = self.get_queryset().filter(hidrometro__apartamento__torre__condominio__id=cond)
        total = qs.aggregate(total=Sum('valor_m3'))['total'] or 0
        return Response({'condominio': cond, 'total_m3': total})
