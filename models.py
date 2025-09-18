from django.db import models

class Condominio(models.Model):
    nome = models.CharField(max_length=255)
    endereco = models.TextField(blank=True)
    cep = models.CharField(max_length=20, blank=True)
    logradouro = models.CharField(max_length=255, blank=True)
    numero = models.CharField(max_length=50, blank=True)
    bairro = models.CharField(max_length=100, blank=True)
    estado = models.CharField(max_length=100, blank=True)
    uf = models.CharField(max_length=2, blank=True)

    def __str__(self):
        return self.nome

class Torre(models.Model):
    identificacao = models.CharField(max_length=50)
    condominio = models.ForeignKey(Condominio, related_name='torres', on_delete=models.CASCADE)

    def __str__(self):
        return f"Torre {self.identificacao} - {self.condominio.nome}"

class Apartamento(models.Model):
    numero = models.CharField(max_length=50)
    torre = models.ForeignKey(Torre, related_name='apartamentos', on_delete=models.CASCADE)

    def __str__(self):
        return f"Apt {self.numero} - Torre {self.torre.identificacao}"

class Pessoa(models.Model):
    TIPO_CHOICES = [('dono','dono'),('inquilino','inquilino'),('morador','morador')]
    nome = models.CharField(max_length=255)
    endereco = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    telefone = models.CharField(max_length=50, blank=True)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    apartamento = models.ForeignKey(Apartamento, related_name='pessoas', on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.nome

class Hidrometro(models.Model):
    codigo_identificador = models.CharField(max_length=100, unique=True)
    apartamento = models.ForeignKey(Apartamento, related_name='hidrometros', on_delete=models.CASCADE)

    def __str__(self):
        return self.codigo_identificador

class Leitura(models.Model):
    PERIODICIDADE = [('semanal','semanal'),('mensal','mensal'),('bimestral','bimestral'),('semestral','semestral'),('anual','anual')]
    hidrometro = models.ForeignKey(Hidrometro, related_name='leituras', on_delete=models.CASCADE)
    data_leitura = models.DateField()
    valor_m3 = models.DecimalField(max_digits=10, decimal_places=3)
    periodicidade = models.CharField(max_length=20, choices=PERIODICIDADE)

    class Meta:
        ordering = ['-data_leitura']

    def __str__(self):
        return f"Leitura {self.hidrometro.codigo_identificador} - {self.data_leitura}"
