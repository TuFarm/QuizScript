from CompiledFiles.SampleVisitor import SampleVisitor
from CompiledFiles.SampleParser import SampleParser
from ASTUtils import *
from functools import reduce

class ASTGeneration(SampleVisitor):
    def visitProgram(self, ctx:SampleParser.ProgramContext):
        return Prog([ctx.expression().accept(self)])

    def visitExpression(self, ctx:SampleParser.ExpressionContext):
        if ctx.expression():
            sign = ""
            if ctx.Add():
                sign = "+"
            elif ctx.Sub():
                sign = "-"
                            
            return BinOp(sign, ctx.expression().accept(self), ctx.term().accept(self))
        else:
            return ctx.term().accept(self)

    def visitTerm(self, ctx: SampleParser.TermContext):
        if ctx.term():
            sign = "*" if ctx.Mul() else "/"
            left = ctx.term().accept(self)
            right = ctx.power().accept(self)
            return BinOp(sign, left, right)

        return ctx.power().accept(self)

    def visitPower(self, ctx: SampleParser.PowerContext):
        left = ctx.factor().accept(self)

        if ctx.Pow():
            right = ctx.power().accept(self)
            return BinOp("^", left, right)

        return left

    def visitFactor(self, ctx:SampleParser.FactorContext):
        if ctx.Integer():
            return self.visitInteger(ctx.Integer())

    def visitInteger(self, node:SampleParser.Integer):
        return Int(int(node.getText()))