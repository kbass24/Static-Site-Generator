class HTMLNode():
    def __init__(self,tag=None,value=None,children=None,props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props
    
    def to_html(self):
        return("This feature is not implemented yet.")
    
    def props_to_html(self):
        if not self:
            return ""
        temp_string = ""
        for x in self:
            temp_string += " " + str(x) + "="
            temp_string += '"' + str(self[x]) + '"'
        return temp_string
    
    def __repr__(self):
        temp_string = ""
        temp_string += str(self.tag)
        temp_string += str(self.value)
        temp_string += str(self.children)
        temp_string += self.props_to_html()
        return str(temp_string)

class LeafNode(HTMLNode):
    def __init__(self,tag,value,props=None):
        super().__init__(tag,value,None,props)

    def to_html(self):
        if not self.value:
            raise ValueError
        elif not self.tag:
            return str(self.value)
        else:
            if not self.props:
                return "<" + str(self.tag) + ">" + str(self.value) + "</" + str(self.tag) + ">"
            temp_string = ""
            for x in self.props:
                temp_string = " {"+x+": "+'"'+self.props[x]+'"'+"}"
            return "<" + str(self.tag) + temp_string + ">" + str(self.value) + "</" + str(self.tag) + ">"
    
    def __repr__(self):
        temp_string = ""
        temp_string += str(self.tag)
        temp_string += str(self.value)
        temp_string += self.props_to_html()
        return str(temp_string)
    
class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag, None, children, props)
    
    def to_html(self):
        if not self.tag:
            raise ValueError ("no provided tag")
        elif not self.children:
            raise ValueError ("no provided tag children")
        else:
            temp_string = ""
            for x in self.children:
                temp_string += x.to_html()
            if not temp_string:
                return "<" + str(self.tag)+ ">" + "</" + str(self.tag) + ">"
            return "<" + str(self.tag)+ ">" + temp_string + "</" + str(self.tag) + ">"

