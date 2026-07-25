import ast, os

class Walker(ast.NodeVisitor):
    def generic_visit(self, node):
        print(type(node).__name__)
        return super().generic_visit(node)

# read all files in example

files = []

# for file in os.scandir("example"):
#     if file.is_file():
#         files.append(file.path)

for file in os.scandir("break"):
    if file.is_file():
        files.append(file.path)

# source = open(files[5]).read()
# tree = ast.parse(source)
# print(ast.dump(tree, indent=4))



SINKS = ["eval", "exec", "os.system", "sys.argv"]

class TaintAnalyzer(ast.NodeVisitor):
    def __init__(self):
        self.tainted = set()      # names currently tainted

    def is_tainted_expr(self, node):
        # A source call directly, e.g. input()
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "input":
            return True
        # A tainted variable
        if isinstance(node, ast.Name) and node.id in self.tainted:
            return True

        if isinstance(node, ast.Call):
            for args in node.args:
                if self.is_tainted_expr(args):
                    return True
        if self.is_sys_argv(node):
            return True
        # A binary op like  a + b  — tainted if EITHER side is tainted
        if isinstance(node, ast.BinOp):
            return self.is_tainted_expr(node.left) or self.is_tainted_expr(node.right)
        # otherwise: clean
        return False

    def call_name(self, func):
        if isinstance(func, ast.Name):
            return func.id

        if isinstance(func, ast.Attribute) and isinstance(func.value, ast.Name):
            return f'{func.value.id}.{func.attr}'

        return None

    def is_sys_argv(self, node):
        if (isinstance(node, ast.Attribute)
                and isinstance(node.value, ast.Name)
                and node.value.id == "sys"
                and node.attr == "argv"):
            return True
        if isinstance(node, ast.Subscript):
            return self.is_sys_argv(node.value)
        return False

    def visit_Assign(self, node):
        # node.targets is a list; for our subset assume one simple Name target
        target_name = node.targets[0].id

        # YOU: decide if node.value is a source call to input()
        # hint: node.value could be a Call whose .func is a Name with id == "input"
        value_is_tainted = self.is_tainted_expr(node.value)

        if value_is_tainted:
            self.tainted.add(target_name)
        # YOU: else, handle the clean case — what should happen to target_name?
        else:
            self.tainted.discard(target_name)

        self.generic_visit(node)

    def visit_Call(self, node):
        # YOU: is this call's func a Name whose id is in SINKS?
        is_sink = self.call_name(node.func) in SINKS

        if is_sink:
            # YOU: check each argument in node.args — is any of them tainted?
            # an arg is tainted if it's a Name whose id is in self.tainted
            for arg in node.args:
                if self.is_tainted_expr(arg):
                    print(f"Warning: tainted data reaches {self.call_name(node.func)} at line {node.lineno}")
                    break

        self.generic_visit(node)
    
    def visit_If(self, node):
        original = self.tainted.copy()
        
        # visit the or else to see if it taints
        
        self.tainted = original.copy()
        for stmt in node.orelse:
            self.visit(stmt)
        
        orelse_tainted = self.tainted.copy()

        #visit the if body to see if it taints
        self.tainted = original.copy()
        for stmt in node.body:
            self.visit(stmt)

        if_tainted = self.tainted.copy()

        self.tainted = if_tainted.union(orelse_tainted)

taint_analyzer = TaintAnalyzer()

for f in files: 
    print('Analysing file:' + f)
    source = open(f).read()
    tree = ast.parse(source)
    taint_analyzer.visit(tree)