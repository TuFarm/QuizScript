# Generated from grammar/QuizScript.g4 by ANTLR 4.9.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO


def serializedATN():
    with StringIO() as buf:
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\3\31")
        buf.write("o\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7\t\7\4\b")
        buf.write("\t\b\4\t\t\t\4\n\t\n\3\2\3\2\3\2\3\2\7\2\31\n\2\f\2\16")
        buf.write("\2\34\13\2\3\2\3\2\3\2\3\3\3\3\3\3\5\3$\n\3\3\4\3\4\3")
        buf.write("\4\3\4\3\4\3\5\3\5\3\5\3\5\7\5/\n\5\f\5\16\5\62\13\5\3")
        buf.write("\5\3\5\3\6\3\6\3\6\3\6\3\6\3\6\6\6<\n\6\r\6\16\6=\3\6")
        buf.write("\3\6\3\7\3\7\3\7\5\7E\n\7\3\7\3\7\3\b\3\b\3\t\3\t\3\t")
        buf.write("\3\t\3\t\3\t\3\t\3\t\3\t\3\t\3\t\7\tV\n\t\f\t\16\tY\13")
        buf.write("\t\5\t[\n\t\3\t\3\t\5\t_\n\t\3\t\3\t\3\t\3\t\3\t\3\t\7")
        buf.write("\tg\n\t\f\t\16\tj\13\t\3\n\3\n\3\n\3\n\2\3\20\13\2\4\6")
        buf.write("\b\n\f\16\20\22\2\4\3\2\16\17\3\2\20\21\2r\2\24\3\2\2")
        buf.write("\2\4#\3\2\2\2\6%\3\2\2\2\b*\3\2\2\2\n\65\3\2\2\2\fA\3")
        buf.write("\2\2\2\16H\3\2\2\2\20^\3\2\2\2\22k\3\2\2\2\24\25\7\3\2")
        buf.write("\2\25\26\7\25\2\2\26\32\7\4\2\2\27\31\5\4\3\2\30\27\3")
        buf.write("\2\2\2\31\34\3\2\2\2\32\30\3\2\2\2\32\33\3\2\2\2\33\35")
        buf.write("\3\2\2\2\34\32\3\2\2\2\35\36\7\5\2\2\36\37\7\2\2\3\37")
        buf.write("\3\3\2\2\2 $\5\6\4\2!$\5\b\5\2\"$\5\n\6\2# \3\2\2\2#!")
        buf.write("\3\2\2\2#\"\3\2\2\2$\5\3\2\2\2%&\7\6\2\2&\'\7\27\2\2\'")
        buf.write("(\7\7\2\2()\5\20\t\2)\7\3\2\2\2*+\7\b\2\2+,\5\20\t\2,")
        buf.write("\60\7\4\2\2-/\5\4\3\2.-\3\2\2\2/\62\3\2\2\2\60.\3\2\2")
        buf.write("\2\60\61\3\2\2\2\61\63\3\2\2\2\62\60\3\2\2\2\63\64\7\5")
        buf.write("\2\2\64\t\3\2\2\2\65\66\7\t\2\2\66\67\7\25\2\2\678\7\n")
        buf.write("\2\289\5\20\t\29;\7\4\2\2:<\5\f\7\2;:\3\2\2\2<=\3\2\2")
        buf.write("\2=;\3\2\2\2=>\3\2\2\2>?\3\2\2\2?@\7\5\2\2@\13\3\2\2\2")
        buf.write("AB\7\13\2\2BD\7\25\2\2CE\5\16\b\2DC\3\2\2\2DE\3\2\2\2")
        buf.write("EF\3\2\2\2FG\7\f\2\2G\r\3\2\2\2HI\7\r\2\2I\17\3\2\2\2")
        buf.write("JK\b\t\1\2KL\7\22\2\2LM\5\20\t\2MN\7\23\2\2N_\3\2\2\2")
        buf.write("O_\7\26\2\2PQ\7\27\2\2QZ\7\22\2\2RW\5\20\t\2ST\7\24\2")
        buf.write("\2TV\5\20\t\2US\3\2\2\2VY\3\2\2\2WU\3\2\2\2WX\3\2\2\2")
        buf.write("X[\3\2\2\2YW\3\2\2\2ZR\3\2\2\2Z[\3\2\2\2[\\\3\2\2\2\\")
        buf.write("_\7\23\2\2]_\7\27\2\2^J\3\2\2\2^O\3\2\2\2^P\3\2\2\2^]")
        buf.write("\3\2\2\2_h\3\2\2\2`a\f\b\2\2ab\t\2\2\2bg\5\20\t\tcd\f")
        buf.write("\7\2\2de\t\3\2\2eg\5\20\t\bf`\3\2\2\2fc\3\2\2\2gj\3\2")
        buf.write("\2\2hf\3\2\2\2hi\3\2\2\2i\21\3\2\2\2jh\3\2\2\2kl\5\20")
        buf.write("\t\2lm\7\2\2\3m\23\3\2\2\2\f\32#\60=DWZ^fh")
        return buf.getvalue()


class QuizScriptParser ( Parser ):

    grammarFileName = "QuizScript.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'quiz'", "'{'", "'}'", "'let'", "'='", 
                     "'repeat'", "'question'", "'point'", "'option'", "'endline'", 
                     "'correct'", "'*'", "'/'", "'+'", "'-'", "'('", "')'", 
                     "','" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "STRING", "NUM", 
                      "ID", "COMMENT", "WS" ]

    RULE_quiz = 0
    RULE_stmt = 1
    RULE_let = 2
    RULE_repeat = 3
    RULE_question = 4
    RULE_option = 5
    RULE_correct = 6
    RULE_expr = 7
    RULE_exprOnly = 8

    ruleNames =  [ "quiz", "stmt", "let", "repeat", "question", "option", 
                   "correct", "expr", "exprOnly" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    T__5=6
    T__6=7
    T__7=8
    T__8=9
    T__9=10
    T__10=11
    T__11=12
    T__12=13
    T__13=14
    T__14=15
    T__15=16
    T__16=17
    T__17=18
    STRING=19
    NUM=20
    ID=21
    COMMENT=22
    WS=23

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class QuizContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def STRING(self):
            return self.getToken(QuizScriptParser.STRING, 0)

        def EOF(self):
            return self.getToken(QuizScriptParser.EOF, 0)

        def stmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuizScriptParser.StmtContext)
            else:
                return self.getTypedRuleContext(QuizScriptParser.StmtContext,i)


        def getRuleIndex(self):
            return QuizScriptParser.RULE_quiz

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitQuiz" ):
                return visitor.visitQuiz(self)
            else:
                return visitor.visitChildren(self)




    def quiz(self):

        localctx = QuizScriptParser.QuizContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_quiz)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 18
            self.match(QuizScriptParser.T__0)
            self.state = 19
            self.match(QuizScriptParser.STRING)
            self.state = 20
            self.match(QuizScriptParser.T__1)
            self.state = 24
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << QuizScriptParser.T__3) | (1 << QuizScriptParser.T__5) | (1 << QuizScriptParser.T__6))) != 0):
                self.state = 21
                self.stmt()
                self.state = 26
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 27
            self.match(QuizScriptParser.T__2)
            self.state = 28
            self.match(QuizScriptParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def let(self):
            return self.getTypedRuleContext(QuizScriptParser.LetContext,0)


        def repeat(self):
            return self.getTypedRuleContext(QuizScriptParser.RepeatContext,0)


        def question(self):
            return self.getTypedRuleContext(QuizScriptParser.QuestionContext,0)


        def getRuleIndex(self):
            return QuizScriptParser.RULE_stmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStmt" ):
                return visitor.visitStmt(self)
            else:
                return visitor.visitChildren(self)




    def stmt(self):

        localctx = QuizScriptParser.StmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_stmt)
        try:
            self.state = 33
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [QuizScriptParser.T__3]:
                self.enterOuterAlt(localctx, 1)
                self.state = 30
                self.let()
                pass
            elif token in [QuizScriptParser.T__5]:
                self.enterOuterAlt(localctx, 2)
                self.state = 31
                self.repeat()
                pass
            elif token in [QuizScriptParser.T__6]:
                self.enterOuterAlt(localctx, 3)
                self.state = 32
                self.question()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LetContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(QuizScriptParser.ID, 0)

        def expr(self):
            return self.getTypedRuleContext(QuizScriptParser.ExprContext,0)


        def getRuleIndex(self):
            return QuizScriptParser.RULE_let

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLet" ):
                return visitor.visitLet(self)
            else:
                return visitor.visitChildren(self)




    def let(self):

        localctx = QuizScriptParser.LetContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_let)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 35
            self.match(QuizScriptParser.T__3)
            self.state = 36
            self.match(QuizScriptParser.ID)
            self.state = 37
            self.match(QuizScriptParser.T__4)
            self.state = 38
            self.expr(0)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RepeatContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self):
            return self.getTypedRuleContext(QuizScriptParser.ExprContext,0)


        def stmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuizScriptParser.StmtContext)
            else:
                return self.getTypedRuleContext(QuizScriptParser.StmtContext,i)


        def getRuleIndex(self):
            return QuizScriptParser.RULE_repeat

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRepeat" ):
                return visitor.visitRepeat(self)
            else:
                return visitor.visitChildren(self)




    def repeat(self):

        localctx = QuizScriptParser.RepeatContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_repeat)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 40
            self.match(QuizScriptParser.T__5)
            self.state = 41
            self.expr(0)
            self.state = 42
            self.match(QuizScriptParser.T__1)
            self.state = 46
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << QuizScriptParser.T__3) | (1 << QuizScriptParser.T__5) | (1 << QuizScriptParser.T__6))) != 0):
                self.state = 43
                self.stmt()
                self.state = 48
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 49
            self.match(QuizScriptParser.T__2)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class QuestionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def STRING(self):
            return self.getToken(QuizScriptParser.STRING, 0)

        def expr(self):
            return self.getTypedRuleContext(QuizScriptParser.ExprContext,0)


        def option(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuizScriptParser.OptionContext)
            else:
                return self.getTypedRuleContext(QuizScriptParser.OptionContext,i)


        def getRuleIndex(self):
            return QuizScriptParser.RULE_question

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitQuestion" ):
                return visitor.visitQuestion(self)
            else:
                return visitor.visitChildren(self)




    def question(self):

        localctx = QuizScriptParser.QuestionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_question)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 51
            self.match(QuizScriptParser.T__6)
            self.state = 52
            self.match(QuizScriptParser.STRING)
            self.state = 53
            self.match(QuizScriptParser.T__7)
            self.state = 54
            self.expr(0)
            self.state = 55
            self.match(QuizScriptParser.T__1)
            self.state = 57 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 56
                self.option()
                self.state = 59 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==QuizScriptParser.T__8):
                    break

            self.state = 61
            self.match(QuizScriptParser.T__2)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OptionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def STRING(self):
            return self.getToken(QuizScriptParser.STRING, 0)

        def correct(self):
            return self.getTypedRuleContext(QuizScriptParser.CorrectContext,0)


        def getRuleIndex(self):
            return QuizScriptParser.RULE_option

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOption" ):
                return visitor.visitOption(self)
            else:
                return visitor.visitChildren(self)




    def option(self):

        localctx = QuizScriptParser.OptionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_option)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 63
            self.match(QuizScriptParser.T__8)
            self.state = 64
            self.match(QuizScriptParser.STRING)
            self.state = 66
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==QuizScriptParser.T__10:
                self.state = 65
                self.correct()


            self.state = 68
            self.match(QuizScriptParser.T__9)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CorrectContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return QuizScriptParser.RULE_correct

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCorrect" ):
                return visitor.visitCorrect(self)
            else:
                return visitor.visitChildren(self)




    def correct(self):

        localctx = QuizScriptParser.CorrectContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_correct)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 70
            self.match(QuizScriptParser.T__10)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return QuizScriptParser.RULE_expr

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)


    class FuncCallContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QuizScriptParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(QuizScriptParser.ID, 0)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuizScriptParser.ExprContext)
            else:
                return self.getTypedRuleContext(QuizScriptParser.ExprContext,i)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFuncCall" ):
                return visitor.visitFuncCall(self)
            else:
                return visitor.visitChildren(self)


    class VariableContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QuizScriptParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(QuizScriptParser.ID, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVariable" ):
                return visitor.visitVariable(self)
            else:
                return visitor.visitChildren(self)


    class NumberContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QuizScriptParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def NUM(self):
            return self.getToken(QuizScriptParser.NUM, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNumber" ):
                return visitor.visitNumber(self)
            else:
                return visitor.visitChildren(self)


    class MulDivContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QuizScriptParser.ExprContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuizScriptParser.ExprContext)
            else:
                return self.getTypedRuleContext(QuizScriptParser.ExprContext,i)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMulDiv" ):
                return visitor.visitMulDiv(self)
            else:
                return visitor.visitChildren(self)


    class AddSubContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QuizScriptParser.ExprContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuizScriptParser.ExprContext)
            else:
                return self.getTypedRuleContext(QuizScriptParser.ExprContext,i)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAddSub" ):
                return visitor.visitAddSub(self)
            else:
                return visitor.visitChildren(self)


    class ParensContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a QuizScriptParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(QuizScriptParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParens" ):
                return visitor.visitParens(self)
            else:
                return visitor.visitChildren(self)



    def expr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = QuizScriptParser.ExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 14
        self.enterRecursionRule(localctx, 14, self.RULE_expr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 92
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,7,self._ctx)
            if la_ == 1:
                localctx = QuizScriptParser.ParensContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 73
                self.match(QuizScriptParser.T__15)
                self.state = 74
                self.expr(0)
                self.state = 75
                self.match(QuizScriptParser.T__16)
                pass

            elif la_ == 2:
                localctx = QuizScriptParser.NumberContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 77
                self.match(QuizScriptParser.NUM)
                pass

            elif la_ == 3:
                localctx = QuizScriptParser.FuncCallContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 78
                self.match(QuizScriptParser.ID)
                self.state = 79
                self.match(QuizScriptParser.T__15)
                self.state = 88
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << QuizScriptParser.T__15) | (1 << QuizScriptParser.NUM) | (1 << QuizScriptParser.ID))) != 0):
                    self.state = 80
                    self.expr(0)
                    self.state = 85
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    while _la==QuizScriptParser.T__17:
                        self.state = 81
                        self.match(QuizScriptParser.T__17)
                        self.state = 82
                        self.expr(0)
                        self.state = 87
                        self._errHandler.sync(self)
                        _la = self._input.LA(1)



                self.state = 90
                self.match(QuizScriptParser.T__16)
                pass

            elif la_ == 4:
                localctx = QuizScriptParser.VariableContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 91
                self.match(QuizScriptParser.ID)
                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 102
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,9,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 100
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,8,self._ctx)
                    if la_ == 1:
                        localctx = QuizScriptParser.MulDivContext(self, QuizScriptParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 94
                        if not self.precpred(self._ctx, 6):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 6)")
                        self.state = 95
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==QuizScriptParser.T__11 or _la==QuizScriptParser.T__12):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 96
                        self.expr(7)
                        pass

                    elif la_ == 2:
                        localctx = QuizScriptParser.AddSubContext(self, QuizScriptParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 97
                        if not self.precpred(self._ctx, 5):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 5)")
                        self.state = 98
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==QuizScriptParser.T__13 or _la==QuizScriptParser.T__14):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 99
                        self.expr(6)
                        pass

             
                self.state = 104
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,9,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class ExprOnlyContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self):
            return self.getTypedRuleContext(QuizScriptParser.ExprContext,0)


        def EOF(self):
            return self.getToken(QuizScriptParser.EOF, 0)

        def getRuleIndex(self):
            return QuizScriptParser.RULE_exprOnly

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExprOnly" ):
                return visitor.visitExprOnly(self)
            else:
                return visitor.visitChildren(self)




    def exprOnly(self):

        localctx = QuizScriptParser.ExprOnlyContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_exprOnly)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 105
            self.expr(0)
            self.state = 106
            self.match(QuizScriptParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[7] = self.expr_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expr_sempred(self, localctx:ExprContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 6)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 5)
         




