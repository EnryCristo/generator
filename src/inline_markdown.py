from textnode import *
import re
from textnode import TextNode, TextType


def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        split_nodes = []
        sections = old_node.text.split(delimiter)
        if len(sections) % 2 == 0:
            raise ValueError("invalid markdown, formatted section not closed")
        for i in range(len(sections)):
            if sections[i] == "":
                continue
            if i % 2 == 0:
                split_nodes.append(TextNode(sections[i], TextType.TEXT))
            else:
                split_nodes.append(TextNode(sections[i], text_type))
        new_nodes.extend(split_nodes)
    return new_nodes


def extract_markdown_images(text):
    matches = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches

def extract_markdown_links(text):
    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches

def split_nodes_image(old_nodes):
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        tuplass = extract_markdown_images(old_node.text)
        texto_a_ser_cortado = old_node.text
        if tuplass:
            for i in range(len(tuplass)):
                split_result = texto_a_ser_cortado.split(f"![{tuplass[i][0]}]({tuplass[i][1]})", 1)
                
                if split_result[0]:
                    new_nodes.append(TextNode(split_result[0], TextType.TEXT))
                texto_a_ser_cortado = split_result[1]
                new_nodes.append(TextNode(tuplass[i][0], TextType.IMAGE, tuplass[i][1]))
            if texto_a_ser_cortado:
                new_nodes.append(TextNode(texto_a_ser_cortado, TextType.TEXT))
        else:
            new_nodes.append(old_node)
    return new_nodes

def split_nodes_link(old_nodes):
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        tuplass = extract_markdown_links(old_node.text)
        texto_a_ser_cortado = old_node.text
        if tuplass:
            for i in range(len(tuplass)):
                split_result = texto_a_ser_cortado.split(f"[{tuplass[i][0]}]({tuplass[i][1]})", 1)
                
                if split_result[0]:
                    new_nodes.append(TextNode(split_result[0], TextType.TEXT))
                texto_a_ser_cortado = split_result[1]
                new_nodes.append(TextNode(tuplass[i][0], TextType.LINK, tuplass[i][1]))
            if texto_a_ser_cortado:
                new_nodes.append(TextNode(texto_a_ser_cortado, TextType.TEXT))
        else:
            new_nodes.append(old_node)
    return new_nodes


def text_to_textnodes(text):
    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    
    return [n for n in nodes if not (n.text_type == TextType.TEXT and n.text == "")]