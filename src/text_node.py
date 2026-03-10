from enum import Enum
from htmlnode import LeafNode

class TextType(Enum):
    TEXT = ""
    BOLD = "**Bold text**"
    ITALIC = "_Italic text_"
    CODE = "'Code text'"
    LINK = "[anchor text](url)"
    IMAGE = "![alt text](url)"

class TextNode:
    def __init__(self,text,text_type,url=None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other):
        if self.text == other.text and self.text_type == other.text_type and self.url == other.url:
            return True
        else:
            return False

    def __repr__(self):
        temp_string = "TextNode("
        temp_string += str(self.text) + ", "
        temp_string += str(self.text_type) + ", "
        temp_string += str(self.url)
        temp_string += ")"
        return temp_string
    
def text_node_to_html_node(TextNode):
    if TextNode.text_type == TextType.TEXT:
        return LeafNode(None,TextNode.text)
    elif TextNode.text_type == TextType.BOLD:
        return LeafNode("b", TextNode.text)
    elif TextNode.text_type == TextType.ITALIC:
        return LeafNode("i", TextNode.text)
    elif TextNode.text_type == TextType.CODE:
        return LeafNode("code",TextNode.text)
    elif TextNode.text_type == TextType.LINK:
        return LeafNode("a", TextNode.text,{"href": TextNode.url})
    elif TextNode.text_type == TextType.IMAGE:
        return LeafNode("img", "", {"src": TextNode.url, "alt": TextNode.text})