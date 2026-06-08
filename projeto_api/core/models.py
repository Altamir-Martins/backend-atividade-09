"""
Autor: Altamir Martins
Descrição: Definição dos modelos para a aplicação core.
"""
from django.db import models


class Produto(models.Model):
    titulo = models.CharField(max_length=100)
    detalhes = models.TextField(blank=True)

    def __str__(self):
        return self.titulo
