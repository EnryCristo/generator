import unittest
from htmlnode import *

class TestaLeafNode(unittest.TestCase):
    def testa_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def testa_leaf_to_html_a(self):
        node = LeafNode("a", "Como sair da guarda", {"href":"www.graciebarra.com.br"})
        self.assertEqual(node.to_html(), '<a href="www.graciebarra.com.br">Como sair da guarda</a>')