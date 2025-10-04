from htmlnode import *

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, None, props)
    
    def to_html(self):
        if self.value is None:
            raise ValueError
    
        if self.tag is None:
            return self.value
        
        propriedades = ""
        if self.props:
            propriedades = self.props_to_html()
        
        return f'<{self.tag}{propriedades}>{self.value}</{self.tag}>'
    
