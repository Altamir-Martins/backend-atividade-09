"""
Autor: Altamir Martins
Descrição: Testes automatizados para a API de Produtos.
"""
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Produto


class ProdutoAPITests(APITestCase):
    def setUp(self):
        self.produto = Produto.objects.create(titulo='Caneta', detalhes='Escrita')

    def test_list_produtos(self):
        response = self.client.get(reverse('produto-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)

    def test_create_produto(self):
        data = {'titulo': 'Lápis', 'detalhes': 'Grafite'}
        response = self.client.post(reverse('produto-list'), data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Produto.objects.count(), 2)

    def test_update_produto(self):
        response = self.client.put(
            reverse('produto-detail', kwargs={'pk': self.produto.pk}),
            {'titulo': 'Caneta Azul', 'detalhes': 'Escrita azul'},
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.produto.refresh_from_db()
        self.assertEqual(self.produto.titulo, 'Caneta Azul')

    def test_delete_produto(self):
        response = self.client.delete(reverse('produto-detail', kwargs={'pk': self.produto.pk}))
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Produto.objects.count(), 0)
