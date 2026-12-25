# Generated from grammar/QuizScript.g4 by ANTLR 4.9.2
from antlr4 import *
if __name__ is not None and "." in __name__:
    from .QuizScriptParser import QuizScriptParser
else:
    from QuizScriptParser import QuizScriptParser

# This class defines a complete generic visitor for a parse tree produced by QuizScriptParser.

class QuizScriptVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by QuizScriptParser#quiz.
    def visitQuiz(self, ctx:QuizScriptParser.QuizContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuizScriptParser#stmt.
    def visitStmt(self, ctx:QuizScriptParser.StmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuizScriptParser#let.
    def visitLet(self, ctx:QuizScriptParser.LetContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuizScriptParser#repeat.
    def visitRepeat(self, ctx:QuizScriptParser.RepeatContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuizScriptParser#question.
    def visitQuestion(self, ctx:QuizScriptParser.QuestionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuizScriptParser#option.
    def visitOption(self, ctx:QuizScriptParser.OptionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuizScriptParser#correct.
    def visitCorrect(self, ctx:QuizScriptParser.CorrectContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuizScriptParser#expression.
    def visitExpression(self, ctx:QuizScriptParser.ExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuizScriptParser#term.
    def visitTerm(self, ctx:QuizScriptParser.TermContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuizScriptParser#factor.
    def visitFactor(self, ctx:QuizScriptParser.FactorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuizScriptParser#call.
    def visitCall(self, ctx:QuizScriptParser.CallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuizScriptParser#exprOnly.
    def visitExprOnly(self, ctx:QuizScriptParser.ExprOnlyContext):
        return self.visitChildren(ctx)



del QuizScriptParser