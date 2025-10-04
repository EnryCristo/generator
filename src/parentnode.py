from htmlnode import *

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag, None, children, props)
    
    def to_html(self):
        if self.tag is None:
            raise ValueError("Faltou a tag")
    
        if self.children is None:
            raise ValueError("Não há filhos!")
        
        propriedades = ""
        if self.props:
            propriedades = self.props_to_html()
        
        children_html = ""

        for c in self.children:
            children_html += c.to_html()

        html_convertido = f'<{self.tag}{propriedades}>{children_html}</{self.tag}>'
        
        return html_convertido