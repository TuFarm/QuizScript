# Generated from grammar/QuizScript.g4 by ANTLR 4.9.2
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
    from typing import TextIO
else:
    from typing.io import TextIO



def serializedATN():
    with StringIO() as buf:
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\2\31")
        buf.write("\u00aa\b\1\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7")
        buf.write("\t\7\4\b\t\b\4\t\t\t\4\n\t\n\4\13\t\13\4\f\t\f\4\r\t\r")
        buf.write("\4\16\t\16\4\17\t\17\4\20\t\20\4\21\t\21\4\22\t\22\4\23")
        buf.write("\t\23\4\24\t\24\4\25\t\25\4\26\t\26\4\27\t\27\4\30\t\30")
        buf.write("\3\2\3\2\3\2\3\2\3\2\3\3\3\3\3\4\3\4\3\5\3\5\3\5\3\5\3")
        buf.write("\6\3\6\3\7\3\7\3\7\3\7\3\7\3\7\3\7\3\b\3\b\3\b\3\b\3\b")
        buf.write("\3\b\3\b\3\b\3\b\3\t\3\t\3\t\3\t\3\t\3\t\3\n\3\n\3\n\3")
        buf.write("\n\3\n\3\n\3\n\3\13\3\13\3\13\3\13\3\13\3\13\3\13\3\13")
        buf.write("\3\f\3\f\3\f\3\f\3\f\3\f\3\f\3\f\3\r\3\r\3\16\3\16\3\17")
        buf.write("\3\17\3\20\3\20\3\21\3\21\3\22\3\22\3\23\3\23\3\24\3\24")
        buf.write("\3\24\3\24\7\24\u0080\n\24\f\24\16\24\u0083\13\24\3\24")
        buf.write("\3\24\3\25\6\25\u0088\n\25\r\25\16\25\u0089\3\25\3\25")
        buf.write("\6\25\u008e\n\25\r\25\16\25\u008f\5\25\u0092\n\25\3\26")
        buf.write("\3\26\7\26\u0096\n\26\f\26\16\26\u0099\13\26\3\27\3\27")
        buf.write("\7\27\u009d\n\27\f\27\16\27\u00a0\13\27\3\27\3\27\3\30")
        buf.write("\6\30\u00a5\n\30\r\30\16\30\u00a6\3\30\3\30\2\2\31\3\3")
        buf.write("\5\4\7\5\t\6\13\7\r\b\17\t\21\n\23\13\25\f\27\r\31\16")
        buf.write("\33\17\35\20\37\21!\22#\23%\24\'\25)\26+\27-\30/\31\3")
        buf.write("\2\t\4\2$$^^\6\2\f\f\17\17$$^^\3\2\62;\5\2C\\aac|\6\2")
        buf.write("\62;C\\aac|\4\2\f\f\17\17\5\2\13\f\17\17\"\"\2\u00b1\2")
        buf.write("\3\3\2\2\2\2\5\3\2\2\2\2\7\3\2\2\2\2\t\3\2\2\2\2\13\3")
        buf.write("\2\2\2\2\r\3\2\2\2\2\17\3\2\2\2\2\21\3\2\2\2\2\23\3\2")
        buf.write("\2\2\2\25\3\2\2\2\2\27\3\2\2\2\2\31\3\2\2\2\2\33\3\2\2")
        buf.write("\2\2\35\3\2\2\2\2\37\3\2\2\2\2!\3\2\2\2\2#\3\2\2\2\2%")
        buf.write("\3\2\2\2\2\'\3\2\2\2\2)\3\2\2\2\2+\3\2\2\2\2-\3\2\2\2")
        buf.write("\2/\3\2\2\2\3\61\3\2\2\2\5\66\3\2\2\2\78\3\2\2\2\t:\3")
        buf.write("\2\2\2\13>\3\2\2\2\r@\3\2\2\2\17G\3\2\2\2\21P\3\2\2\2")
        buf.write("\23V\3\2\2\2\25]\3\2\2\2\27e\3\2\2\2\31m\3\2\2\2\33o\3")
        buf.write("\2\2\2\35q\3\2\2\2\37s\3\2\2\2!u\3\2\2\2#w\3\2\2\2%y\3")
        buf.write("\2\2\2\'{\3\2\2\2)\u0087\3\2\2\2+\u0093\3\2\2\2-\u009a")
        buf.write("\3\2\2\2/\u00a4\3\2\2\2\61\62\7s\2\2\62\63\7w\2\2\63\64")
        buf.write("\7k\2\2\64\65\7|\2\2\65\4\3\2\2\2\66\67\7}\2\2\67\6\3")
        buf.write("\2\2\289\7\177\2\29\b\3\2\2\2:;\7n\2\2;<\7g\2\2<=\7v\2")
        buf.write("\2=\n\3\2\2\2>?\7?\2\2?\f\3\2\2\2@A\7t\2\2AB\7g\2\2BC")
        buf.write("\7r\2\2CD\7g\2\2DE\7c\2\2EF\7v\2\2F\16\3\2\2\2GH\7s\2")
        buf.write("\2HI\7w\2\2IJ\7g\2\2JK\7u\2\2KL\7v\2\2LM\7k\2\2MN\7q\2")
        buf.write("\2NO\7p\2\2O\20\3\2\2\2PQ\7r\2\2QR\7q\2\2RS\7k\2\2ST\7")
        buf.write("p\2\2TU\7v\2\2U\22\3\2\2\2VW\7q\2\2WX\7r\2\2XY\7v\2\2")
        buf.write("YZ\7k\2\2Z[\7q\2\2[\\\7p\2\2\\\24\3\2\2\2]^\7g\2\2^_\7")
        buf.write("p\2\2_`\7f\2\2`a\7n\2\2ab\7k\2\2bc\7p\2\2cd\7g\2\2d\26")
        buf.write("\3\2\2\2ef\7e\2\2fg\7q\2\2gh\7t\2\2hi\7t\2\2ij\7g\2\2")
        buf.write("jk\7e\2\2kl\7v\2\2l\30\3\2\2\2mn\7*\2\2n\32\3\2\2\2op")
        buf.write("\7+\2\2p\34\3\2\2\2qr\7.\2\2r\36\3\2\2\2st\7-\2\2t \3")
        buf.write("\2\2\2uv\7/\2\2v\"\3\2\2\2wx\7,\2\2x$\3\2\2\2yz\7\61\2")
        buf.write("\2z&\3\2\2\2{\u0081\7$\2\2|}\7^\2\2}\u0080\t\2\2\2~\u0080")
        buf.write("\n\3\2\2\177|\3\2\2\2\177~\3\2\2\2\u0080\u0083\3\2\2\2")
        buf.write("\u0081\177\3\2\2\2\u0081\u0082\3\2\2\2\u0082\u0084\3\2")
        buf.write("\2\2\u0083\u0081\3\2\2\2\u0084\u0085\7$\2\2\u0085(\3\2")
        buf.write("\2\2\u0086\u0088\t\4\2\2\u0087\u0086\3\2\2\2\u0088\u0089")
        buf.write("\3\2\2\2\u0089\u0087\3\2\2\2\u0089\u008a\3\2\2\2\u008a")
        buf.write("\u0091\3\2\2\2\u008b\u008d\7\60\2\2\u008c\u008e\t\4\2")
        buf.write("\2\u008d\u008c\3\2\2\2\u008e\u008f\3\2\2\2\u008f\u008d")
        buf.write("\3\2\2\2\u008f\u0090\3\2\2\2\u0090\u0092\3\2\2\2\u0091")
        buf.write("\u008b\3\2\2\2\u0091\u0092\3\2\2\2\u0092*\3\2\2\2\u0093")
        buf.write("\u0097\t\5\2\2\u0094\u0096\t\6\2\2\u0095\u0094\3\2\2\2")
        buf.write("\u0096\u0099\3\2\2\2\u0097\u0095\3\2\2\2\u0097\u0098\3")
        buf.write("\2\2\2\u0098,\3\2\2\2\u0099\u0097\3\2\2\2\u009a\u009e")
        buf.write("\7%\2\2\u009b\u009d\n\7\2\2\u009c\u009b\3\2\2\2\u009d")
        buf.write("\u00a0\3\2\2\2\u009e\u009c\3\2\2\2\u009e\u009f\3\2\2\2")
        buf.write("\u009f\u00a1\3\2\2\2\u00a0\u009e\3\2\2\2\u00a1\u00a2\b")
        buf.write("\27\2\2\u00a2.\3\2\2\2\u00a3\u00a5\t\b\2\2\u00a4\u00a3")
        buf.write("\3\2\2\2\u00a5\u00a6\3\2\2\2\u00a6\u00a4\3\2\2\2\u00a6")
        buf.write("\u00a7\3\2\2\2\u00a7\u00a8\3\2\2\2\u00a8\u00a9\b\30\2")
        buf.write("\2\u00a9\60\3\2\2\2\13\2\177\u0081\u0089\u008f\u0091\u0097")
        buf.write("\u009e\u00a6\3\b\2\2")
        return buf.getvalue()


class QuizScriptLexer(Lexer):

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    T__0 = 1
    T__1 = 2
    T__2 = 3
    T__3 = 4
    T__4 = 5
    T__5 = 6
    T__6 = 7
    T__7 = 8
    T__8 = 9
    T__9 = 10
    T__10 = 11
    T__11 = 12
    T__12 = 13
    T__13 = 14
    Add = 15
    Sub = 16
    Mul = 17
    Div = 18
    STRING = 19
    NUM = 20
    ID = 21
    COMMENT = 22
    WS = 23

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
            "'quiz'", "'{'", "'}'", "'let'", "'='", "'repeat'", "'question'", 
            "'point'", "'option'", "'endline'", "'correct'", "'('", "')'", 
            "','", "'+'", "'-'", "'*'", "'/'" ]

    symbolicNames = [ "<INVALID>",
            "Add", "Sub", "Mul", "Div", "STRING", "NUM", "ID", "COMMENT", 
            "WS" ]

    ruleNames = [ "T__0", "T__1", "T__2", "T__3", "T__4", "T__5", "T__6", 
                  "T__7", "T__8", "T__9", "T__10", "T__11", "T__12", "T__13", 
                  "Add", "Sub", "Mul", "Div", "STRING", "NUM", "ID", "COMMENT", 
                  "WS" ]

    grammarFileName = "QuizScript.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.2")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


