import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode


class TesthtmlNode(unittest.TestCase):
    def test_convert(self):
        prop = {
    "href": "https://www.google.com",
    "target": "_blank",
}

        test = HTMLNode.props_to_html(prop)
        test2 =  ' href="https://www.google.com" target="_blank"'
        self.assertEqual(test, test2)
        
class TestTag(unittest.TestCase):
    def test_tag(self):
        Tag_to_check = "test"

        test = HTMLNode("test")
        self.assertEqual(test.tag, Tag_to_check)

class TestRaise(unittest.TestCase):
    def test_to_html(self):

       test = HTMLNode()
       self.assertEqual(str(test.to_html()),"This feature is not implemented yet.")

class TestLeafNodeTag(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

class TestLeafNodeTag(unittest.TestCase):
    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), '<a {href: "https://www.google.com"}>Click me!</a>')

class TestParentNodeChild(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

class TestParentNodeGrandchild(unittest.TestCase):
    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

class TestParentNodeGrandchild(unittest.TestCase):
    def test_to_html_with_grandchildren_missing(self):
        grandchild_node = LeafNode("b",None)
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertRaises(ValueError, lambda: parent_node.to_html())

if __name__ == "__main__":
    unittest.main()