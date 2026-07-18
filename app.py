import ast

class Walker(ast.NodeVisitor):
    def generic_visit(self, node):
        print(type(node).__name__)
        return super().generic_visit(node)


source = open("example/01_direct_flow.py").read()
tree = ast.parse(source)

walker = Walker()
walker.visit(tree)