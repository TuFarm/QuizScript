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
        buf.write("\u0081\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7\t\7")
        buf.write("\4\b\t\b\4\t\t\t\4\n\t\n\4\13\t\13\4\f\t\f\4\r\t\r\3\2")
        buf.write("\3\2\3\2\3\2\7\2\37\n\2\f\2\16\2\"\13\2\3\2\3\2\3\2\3")
        buf.write("\3\3\3\3\3\5\3*\n\3\3\4\3\4\3\4\3\4\3\4\3\5\3\5\3\5\3")
        buf.write("\5\7\5\65\n\5\f\5\16\58\13\5\3\5\3\5\3\6\3\6\3\6\3\6\3")
        buf.write("\6\3\6\6\6B\n\6\r\6\16\6C\3\6\3\6\3\7\3\7\3\7\5\7K\n\7")
        buf.write("\3\7\3\7\3\b\3\b\3\t\3\t\3\t\3\t\3\t\3\t\7\tW\n\t\f\t")
        buf.write("\16\tZ\13\t\3\n\3\n\3\n\3\n\3\n\3\n\7\nb\n\n\f\n\16\n")
        buf.write("e\13\n\3\13\3\13\3\13\3\13\3\13\3\13\3\13\5\13n\n\13\3")
        buf.write("\f\3\f\3\f\3\f\3\f\7\fu\n\f\f\f\16\fx\13\f\5\fz\n\f\3")
        buf.write("\f\3\f\3\r\3\r\3\r\3\r\2\4\20\22\16\2\4\6\b\n\f\16\20")
        buf.write("\22\24\26\30\2\4\3\2\21\22\3\2\23\24\2\u0081\2\32\3\2")
        buf.write("\2\2\4)\3\2\2\2\6+\3\2\2\2\b\60\3\2\2\2\n;\3\2\2\2\fG")
        buf.write("\3\2\2\2\16N\3\2\2\2\20P\3\2\2\2\22[\3\2\2\2\24m\3\2\2")
        buf.write("\2\26o\3\2\2\2\30}\3\2\2\2\32\33\7\3\2\2\33\34\7\25\2")
        buf.write("\2\34 \7\4\2\2\35\37\5\4\3\2\36\35\3\2\2\2\37\"\3\2\2")
        buf.write("\2 \36\3\2\2\2 !\3\2\2\2!#\3\2\2\2\" \3\2\2\2#$\7\5\2")
        buf.write("\2$%\7\2\2\3%\3\3\2\2\2&*\5\6\4\2\'*\5\b\5\2(*\5\n\6\2")
        buf.write(")&\3\2\2\2)\'\3\2\2\2)(\3\2\2\2*\5\3\2\2\2+,\7\6\2\2,")
        buf.write("-\7\27\2\2-.\7\7\2\2./\5\20\t\2/\7\3\2\2\2\60\61\7\b\2")
        buf.write("\2\61\62\5\20\t\2\62\66\7\4\2\2\63\65\5\4\3\2\64\63\3")
        buf.write("\2\2\2\658\3\2\2\2\66\64\3\2\2\2\66\67\3\2\2\2\679\3\2")
        buf.write("\2\28\66\3\2\2\29:\7\5\2\2:\t\3\2\2\2;<\7\t\2\2<=\7\25")
        buf.write("\2\2=>\7\n\2\2>?\5\20\t\2?A\7\4\2\2@B\5\f\7\2A@\3\2\2")
        buf.write("\2BC\3\2\2\2CA\3\2\2\2CD\3\2\2\2DE\3\2\2\2EF\7\5\2\2F")
        buf.write("\13\3\2\2\2GH\7\13\2\2HJ\7\25\2\2IK\5\16\b\2JI\3\2\2\2")
        buf.write("JK\3\2\2\2KL\3\2\2\2LM\7\f\2\2M\r\3\2\2\2NO\7\r\2\2O\17")
        buf.write("\3\2\2\2PQ\b\t\1\2QR\5\22\n\2RX\3\2\2\2ST\f\4\2\2TU\t")
        buf.write("\2\2\2UW\5\22\n\2VS\3\2\2\2WZ\3\2\2\2XV\3\2\2\2XY\3\2")
        buf.write("\2\2Y\21\3\2\2\2ZX\3\2\2\2[\\\b\n\1\2\\]\5\24\13\2]c\3")
        buf.write("\2\2\2^_\f\4\2\2_`\t\3\2\2`b\5\24\13\2a^\3\2\2\2be\3\2")
        buf.write("\2\2ca\3\2\2\2cd\3\2\2\2d\23\3\2\2\2ec\3\2\2\2fg\7\16")
        buf.write("\2\2gh\5\20\t\2hi\7\17\2\2in\3\2\2\2jn\7\26\2\2kn\5\26")
        buf.write("\f\2ln\7\27\2\2mf\3\2\2\2mj\3\2\2\2mk\3\2\2\2ml\3\2\2")
        buf.write("\2n\25\3\2\2\2op\7\27\2\2py\7\16\2\2qv\5\20\t\2rs\7\20")
        buf.write("\2\2su\5\20\t\2tr\3\2\2\2ux\3\2\2\2vt\3\2\2\2vw\3\2\2")
        buf.write("\2wz\3\2\2\2xv\3\2\2\2yq\3\2\2\2yz\3\2\2\2z{\3\2\2\2{")
        buf.write("|\7\17\2\2|\27\3\2\2\2}~\5\20\t\2~\177\7\2\2\3\177\31")
        buf.write("\3\2\2\2\f )\66CJXcmvy")
        return buf.getvalue()


class QuizScriptParser ( Parser ):

    grammarFileName = "QuizScript.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'quiz'", "'{'", "'}'", "'let'", "'='", 
                     "'repeat'", "'question'", "'point'", "'option'", "'endline'", 
                     "'correct'", "'('", "')'", "','", "'+'", "'-'", "'*'", 
                     "'/'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "Add", "Sub", 
                      "Mul", "Div", "STRING", "NUM", "ID", "COMMENT", "WS" ]

    RULE_quiz = 0
    RULE_stmt = 1
    RULE_let = 2
    RULE_repeat = 3
    RULE_question = 4
    RULE_option = 5
    RULE_correct = 6
    RULE_expression = 7
    RULE_term = 8
    RULE_factor = 9
    RULE_call = 10
    RULE_exprOnly = 11

    ruleNames =  [ "quiz", "stmt", "let", "repeat", "question", "option", 
                   "correct", "expression", "term", "factor", "call", "exprOnly" ]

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
    Add=15
    Sub=16
    Mul=17
    Div=18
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
            self.state = 24
            self.match(QuizScriptParser.T__0)
            self.state = 25
            self.match(QuizScriptParser.STRING)
            self.state = 26
            self.match(QuizScriptParser.T__1)
            self.state = 30
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << QuizScriptParser.T__3) | (1 << QuizScriptParser.T__5) | (1 << QuizScriptParser.T__6))) != 0):
                self.state = 27
                self.stmt()
                self.state = 32
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 33
            self.match(QuizScriptParser.T__2)
            self.state = 34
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
            self.state = 39
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [QuizScriptParser.T__3]:
                self.enterOuterAlt(localctx, 1)
                self.state = 36
                self.let()
                pass
            elif token in [QuizScriptParser.T__5]:
                self.enterOuterAlt(localctx, 2)
                self.state = 37
                self.repeat()
                pass
            elif token in [QuizScriptParser.T__6]:
                self.enterOuterAlt(localctx, 3)
                self.state = 38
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

        def expression(self):
            return self.getTypedRuleContext(QuizScriptParser.ExpressionContext,0)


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
            self.state = 41
            self.match(QuizScriptParser.T__3)
            self.state = 42
            self.match(QuizScriptParser.ID)
            self.state = 43
            self.match(QuizScriptParser.T__4)
            self.state = 44
            self.expression(0)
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

        def expression(self):
            return self.getTypedRuleContext(QuizScriptParser.ExpressionContext,0)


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
            self.state = 46
            self.match(QuizScriptParser.T__5)
            self.state = 47
            self.expression(0)
            self.state = 48
            self.match(QuizScriptParser.T__1)
            self.state = 52
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << QuizScriptParser.T__3) | (1 << QuizScriptParser.T__5) | (1 << QuizScriptParser.T__6))) != 0):
                self.state = 49
                self.stmt()
                self.state = 54
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 55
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

        def expression(self):
            return self.getTypedRuleContext(QuizScriptParser.ExpressionContext,0)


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
            self.state = 57
            self.match(QuizScriptParser.T__6)
            self.state = 58
            self.match(QuizScriptParser.STRING)
            self.state = 59
            self.match(QuizScriptParser.T__7)
            self.state = 60
            self.expression(0)
            self.state = 61
            self.match(QuizScriptParser.T__1)
            self.state = 63 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 62
                self.option()
                self.state = 65 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==QuizScriptParser.T__8):
                    break

            self.state = 67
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
            self.state = 69
            self.match(QuizScriptParser.T__8)
            self.state = 70
            self.match(QuizScriptParser.STRING)
            self.state = 72
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==QuizScriptParser.T__10:
                self.state = 71
                self.correct()


            self.state = 74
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
            self.state = 76
            self.match(QuizScriptParser.T__10)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def term(self):
            return self.getTypedRuleContext(QuizScriptParser.TermContext,0)


        def expression(self):
            return self.getTypedRuleContext(QuizScriptParser.ExpressionContext,0)


        def Add(self):
            return self.getToken(QuizScriptParser.Add, 0)

        def Sub(self):
            return self.getToken(QuizScriptParser.Sub, 0)

        def getRuleIndex(self):
            return QuizScriptParser.RULE_expression

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpression" ):
                return visitor.visitExpression(self)
            else:
                return visitor.visitChildren(self)



    def expression(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = QuizScriptParser.ExpressionContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 14
        self.enterRecursionRule(localctx, 14, self.RULE_expression, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 79
            self.term(0)
            self._ctx.stop = self._input.LT(-1)
            self.state = 86
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,5,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = QuizScriptParser.ExpressionContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                    self.state = 81
                    if not self.precpred(self._ctx, 2):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                    self.state = 82
                    _la = self._input.LA(1)
                    if not(_la==QuizScriptParser.Add or _la==QuizScriptParser.Sub):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 83
                    self.term(0) 
                self.state = 88
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,5,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class TermContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def factor(self):
            return self.getTypedRuleContext(QuizScriptParser.FactorContext,0)


        def term(self):
            return self.getTypedRuleContext(QuizScriptParser.TermContext,0)


        def Mul(self):
            return self.getToken(QuizScriptParser.Mul, 0)

        def Div(self):
            return self.getToken(QuizScriptParser.Div, 0)

        def getRuleIndex(self):
            return QuizScriptParser.RULE_term

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTerm" ):
                return visitor.visitTerm(self)
            else:
                return visitor.visitChildren(self)



    def term(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = QuizScriptParser.TermContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 16
        self.enterRecursionRule(localctx, 16, self.RULE_term, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 90
            self.factor()
            self._ctx.stop = self._input.LT(-1)
            self.state = 97
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,6,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = QuizScriptParser.TermContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_term)
                    self.state = 92
                    if not self.precpred(self._ctx, 2):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                    self.state = 93
                    _la = self._input.LA(1)
                    if not(_la==QuizScriptParser.Mul or _la==QuizScriptParser.Div):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 94
                    self.factor() 
                self.state = 99
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,6,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class FactorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expression(self):
            return self.getTypedRuleContext(QuizScriptParser.ExpressionContext,0)


        def NUM(self):
            return self.getToken(QuizScriptParser.NUM, 0)

        def call(self):
            return self.getTypedRuleContext(QuizScriptParser.CallContext,0)


        def ID(self):
            return self.getToken(QuizScriptParser.ID, 0)

        def getRuleIndex(self):
            return QuizScriptParser.RULE_factor

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFactor" ):
                return visitor.visitFactor(self)
            else:
                return visitor.visitChildren(self)




    def factor(self):

        localctx = QuizScriptParser.FactorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_factor)
        try:
            self.state = 107
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,7,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 100
                self.match(QuizScriptParser.T__11)
                self.state = 101
                self.expression(0)
                self.state = 102
                self.match(QuizScriptParser.T__12)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 104
                self.match(QuizScriptParser.NUM)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 105
                self.call()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 106
                self.match(QuizScriptParser.ID)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CallContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(QuizScriptParser.ID, 0)

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuizScriptParser.ExpressionContext)
            else:
                return self.getTypedRuleContext(QuizScriptParser.ExpressionContext,i)


        def getRuleIndex(self):
            return QuizScriptParser.RULE_call

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCall" ):
                return visitor.visitCall(self)
            else:
                return visitor.visitChildren(self)




    def call(self):

        localctx = QuizScriptParser.CallContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_call)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 109
            self.match(QuizScriptParser.ID)
            self.state = 110
            self.match(QuizScriptParser.T__11)
            self.state = 119
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << QuizScriptParser.T__11) | (1 << QuizScriptParser.NUM) | (1 << QuizScriptParser.ID))) != 0):
                self.state = 111
                self.expression(0)
                self.state = 116
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==QuizScriptParser.T__13:
                    self.state = 112
                    self.match(QuizScriptParser.T__13)
                    self.state = 113
                    self.expression(0)
                    self.state = 118
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)



            self.state = 121
            self.match(QuizScriptParser.T__12)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprOnlyContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expression(self):
            return self.getTypedRuleContext(QuizScriptParser.ExpressionContext,0)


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
        self.enterRule(localctx, 22, self.RULE_exprOnly)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 123
            self.expression(0)
            self.state = 124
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
        self._predicates[7] = self.expression_sempred
        self._predicates[8] = self.term_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expression_sempred(self, localctx:ExpressionContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 2)
         

    def term_sempred(self, localctx:TermContext, predIndex:int):
            if predIndex == 1:
                return self.precpred(self._ctx, 2)
         




