import math

from ...antlr.ludii.LudiiParser import LudiiParser
from ...antlr.ludii.LudiiParserVisitor import LudiiParserVisitor
from ..generic_to_pda import Generic_to_PDA


class Ludii_to_PDA(Generic_to_PDA, LudiiParserVisitor):
    def __init__(self):
        super().__init__(LudiiParser, skippable_nodes=[],
                         remove_double_wildcard=[LudiiParser.List_wildcardContext], tree_pruner=None)

    def visit(self, tree):
        # the pattern is the single ludeme of the file, without EOF
        if isinstance(tree, LudiiParser.File_inputContext):
            functions = tree.getTypedRuleContexts(LudiiParser.FunctionContext)
            if len(functions) != 1:
                raise ValueError(f"A Luttern pattern must contain exactly one ludeme, found {len(functions)}")
            tree = functions[0]
        return super().visit(tree)

    def define_boundaries(self, ctx):
        down = sum(1 for c in ctx.children if not isinstance(c, LudiiParser.List_wildcardContext))
        up = math.inf if down < ctx.getChildCount() else down
        return down, up

    def visitArgs(self, ctx):
        if ctx.children and all(isinstance(c, LudiiParser.List_wildcardContext) for c in ctx.children):
            return self._add_up_transition(ctx)
        return self.visitChildren(ctx)

    def visitSimple_compound_wildcard(self, ctx):
        raise NotImplementedError

    def visitMultiple_compound_wildcard(self, ctx):
        raise NotImplementedError
