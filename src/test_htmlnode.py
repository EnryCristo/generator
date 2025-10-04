import unittest
from textnode import *
from htmlnode import *

class TestHTMLNode(unittest.TestCase):
    '''
    def test_imprimir_HTML(self):
        node = HTMLNode("<p>","texto do <p>", None, {"href":"www.bootdev.com"})
        novo_html = node.props_to_html()
        print(novo_html)

    def test_imprimir_tipo(self):
       node = HTMLNode("<p>","texto do <p>", None, {"href":"www.googlessss.com"})
       print(node)

    def test_imprimir_2_dicionarios(self):
        node = HTMLNode("<p>","texto do <p>", None, {"href":"www.googlessss.com", "src":"/caminho/file"})
        novo_html = node.props_to_html()
        print(novo_html)
   ''' 
    def test_to_html_props(self):
        node = HTMLNode("div","Hello, world!",None,{"class": "greeting", "href": "https://boot.dev"},)
        self.assertEqual(
            node.props_to_html(),
            ' class="greeting" href="https://boot.dev"',
        )

    def test_values(self):
        node = HTMLNode("div","I wish I could read",)
        self.assertEqual(node.tag,"div",)
        self.assertEqual(node.value,"I wish I could read",)
        self.assertEqual(node.children,None,)
        self.assertEqual(node.props,None,)

    def test_repr(self):
        node = HTMLNode(
            "p",
            "What a strange world",
            None,
            {"class": "primary"},
        )
        self.assertEqual(
            node.__repr__(),
            "HTMLNode(p, What a strange world, children: None, {'class': 'primary'})",
        )