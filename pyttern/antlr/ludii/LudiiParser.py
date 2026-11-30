# Generated from LudiiParser.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,17,65,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,1,0,5,0,18,8,0,10,0,12,0,21,9,0,1,0,1,0,1,1,1,1,1,1,3,
        1,28,8,1,1,1,1,1,1,1,1,2,1,2,1,2,5,2,36,8,2,10,2,12,2,39,9,2,1,3,
        1,3,1,3,1,3,1,4,1,4,1,4,1,4,3,4,49,8,4,1,5,1,5,1,5,5,5,54,8,5,10,
        5,12,5,57,9,5,1,5,1,5,1,6,1,6,1,7,1,7,1,7,0,0,8,0,2,4,6,8,10,12,
        14,0,0,66,0,19,1,0,0,0,2,24,1,0,0,0,4,37,1,0,0,0,6,40,1,0,0,0,8,
        48,1,0,0,0,10,50,1,0,0,0,12,60,1,0,0,0,14,62,1,0,0,0,16,18,3,2,1,
        0,17,16,1,0,0,0,18,21,1,0,0,0,19,17,1,0,0,0,19,20,1,0,0,0,20,22,
        1,0,0,0,21,19,1,0,0,0,22,23,5,0,0,1,23,1,1,0,0,0,24,27,5,1,0,0,25,
        28,5,13,0,0,26,28,3,12,6,0,27,25,1,0,0,0,27,26,1,0,0,0,28,29,1,0,
        0,0,29,30,3,4,2,0,30,31,5,2,0,0,31,3,1,0,0,0,32,36,3,6,3,0,33,36,
        3,8,4,0,34,36,3,14,7,0,35,32,1,0,0,0,35,33,1,0,0,0,35,34,1,0,0,0,
        36,39,1,0,0,0,37,35,1,0,0,0,37,38,1,0,0,0,38,5,1,0,0,0,39,37,1,0,
        0,0,40,41,5,13,0,0,41,42,5,3,0,0,42,43,3,8,4,0,43,7,1,0,0,0,44,49,
        3,2,1,0,45,49,3,10,5,0,46,49,5,13,0,0,47,49,3,12,6,0,48,44,1,0,0,
        0,48,45,1,0,0,0,48,46,1,0,0,0,48,47,1,0,0,0,49,9,1,0,0,0,50,55,5,
        6,0,0,51,54,3,8,4,0,52,54,3,14,7,0,53,51,1,0,0,0,53,52,1,0,0,0,54,
        57,1,0,0,0,55,53,1,0,0,0,55,56,1,0,0,0,56,58,1,0,0,0,57,55,1,0,0,
        0,58,59,5,7,0,0,59,11,1,0,0,0,60,61,5,12,0,0,61,13,1,0,0,0,62,63,
        5,11,0,0,63,15,1,0,0,0,7,19,27,35,37,48,53,55
    ]

class LudiiParser ( Parser ):

    grammarFileName = "LudiiParser.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'('", "')'", "':'", "','", "';'", "'{'", 
                     "'}'", "<INVALID>", "<INVALID>", "<INVALID>", "'?*'", 
                     "'?'" ]

    symbolicNames = [ "<INVALID>", "LPAREN", "RPAREN", "COLON", "COMMA", 
                      "SEMI_COLON", "LBRACE", "RBRACE", "WS", "COMMENT", 
                      "LINE_COMMENT", "LIST_WILDCARD", "WILDCARD", "NAME", 
                      "STRING", "LITERAL", "NUMBER", "REFERENCE" ]

    RULE_file_input = 0
    RULE_function = 1
    RULE_args = 2
    RULE_named_argument = 3
    RULE_argument = 4
    RULE_lst = 5
    RULE_simple_wildcard = 6
    RULE_list_wildcard = 7

    ruleNames =  [ "file_input", "function", "args", "named_argument", "argument", 
                   "lst", "simple_wildcard", "list_wildcard" ]

    EOF = Token.EOF
    LPAREN=1
    RPAREN=2
    COLON=3
    COMMA=4
    SEMI_COLON=5
    LBRACE=6
    RBRACE=7
    WS=8
    COMMENT=9
    LINE_COMMENT=10
    LIST_WILDCARD=11
    WILDCARD=12
    NAME=13
    STRING=14
    LITERAL=15
    NUMBER=16
    REFERENCE=17

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class File_inputContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(LudiiParser.EOF, 0)

        def function(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(LudiiParser.FunctionContext)
            else:
                return self.getTypedRuleContext(LudiiParser.FunctionContext,i)


        def getRuleIndex(self):
            return LudiiParser.RULE_file_input

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFile_input" ):
                listener.enterFile_input(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFile_input" ):
                listener.exitFile_input(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFile_input" ):
                return visitor.visitFile_input(self)
            else:
                return visitor.visitChildren(self)




    def file_input(self):

        localctx = LudiiParser.File_inputContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_file_input)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 19
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==1:
                self.state = 16
                self.function()
                self.state = 21
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 22
            self.match(LudiiParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FunctionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LPAREN(self):
            return self.getToken(LudiiParser.LPAREN, 0)

        def args(self):
            return self.getTypedRuleContext(LudiiParser.ArgsContext,0)


        def RPAREN(self):
            return self.getToken(LudiiParser.RPAREN, 0)

        def NAME(self):
            return self.getToken(LudiiParser.NAME, 0)

        def simple_wildcard(self):
            return self.getTypedRuleContext(LudiiParser.Simple_wildcardContext,0)


        def getRuleIndex(self):
            return LudiiParser.RULE_function

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFunction" ):
                listener.enterFunction(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFunction" ):
                listener.exitFunction(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFunction" ):
                return visitor.visitFunction(self)
            else:
                return visitor.visitChildren(self)




    def function(self):

        localctx = LudiiParser.FunctionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_function)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 24
            self.match(LudiiParser.LPAREN)
            self.state = 27
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [13]:
                self.state = 25
                self.match(LudiiParser.NAME)
                pass
            elif token in [12]:
                self.state = 26
                self.simple_wildcard()
                pass
            else:
                raise NoViableAltException(self)

            self.state = 29
            self.args()
            self.state = 30
            self.match(LudiiParser.RPAREN)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArgsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def named_argument(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(LudiiParser.Named_argumentContext)
            else:
                return self.getTypedRuleContext(LudiiParser.Named_argumentContext,i)


        def argument(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(LudiiParser.ArgumentContext)
            else:
                return self.getTypedRuleContext(LudiiParser.ArgumentContext,i)


        def list_wildcard(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(LudiiParser.List_wildcardContext)
            else:
                return self.getTypedRuleContext(LudiiParser.List_wildcardContext,i)


        def getRuleIndex(self):
            return LudiiParser.RULE_args

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterArgs" ):
                listener.enterArgs(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitArgs" ):
                listener.exitArgs(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArgs" ):
                return visitor.visitArgs(self)
            else:
                return visitor.visitChildren(self)




    def args(self):

        localctx = LudiiParser.ArgsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_args)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 37
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 14402) != 0):
                self.state = 35
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,2,self._ctx)
                if la_ == 1:
                    self.state = 32
                    self.named_argument()
                    pass

                elif la_ == 2:
                    self.state = 33
                    self.argument()
                    pass

                elif la_ == 3:
                    self.state = 34
                    self.list_wildcard()
                    pass


                self.state = 39
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Named_argumentContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NAME(self):
            return self.getToken(LudiiParser.NAME, 0)

        def COLON(self):
            return self.getToken(LudiiParser.COLON, 0)

        def argument(self):
            return self.getTypedRuleContext(LudiiParser.ArgumentContext,0)


        def getRuleIndex(self):
            return LudiiParser.RULE_named_argument

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterNamed_argument" ):
                listener.enterNamed_argument(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitNamed_argument" ):
                listener.exitNamed_argument(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNamed_argument" ):
                return visitor.visitNamed_argument(self)
            else:
                return visitor.visitChildren(self)




    def named_argument(self):

        localctx = LudiiParser.Named_argumentContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_named_argument)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 40
            self.match(LudiiParser.NAME)
            self.state = 41
            self.match(LudiiParser.COLON)
            self.state = 42
            self.argument()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArgumentContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def function(self):
            return self.getTypedRuleContext(LudiiParser.FunctionContext,0)


        def lst(self):
            return self.getTypedRuleContext(LudiiParser.LstContext,0)


        def NAME(self):
            return self.getToken(LudiiParser.NAME, 0)

        def simple_wildcard(self):
            return self.getTypedRuleContext(LudiiParser.Simple_wildcardContext,0)


        def getRuleIndex(self):
            return LudiiParser.RULE_argument

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterArgument" ):
                listener.enterArgument(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitArgument" ):
                listener.exitArgument(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArgument" ):
                return visitor.visitArgument(self)
            else:
                return visitor.visitChildren(self)




    def argument(self):

        localctx = LudiiParser.ArgumentContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_argument)
        try:
            self.state = 48
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1]:
                self.enterOuterAlt(localctx, 1)
                self.state = 44
                self.function()
                pass
            elif token in [6]:
                self.enterOuterAlt(localctx, 2)
                self.state = 45
                self.lst()
                pass
            elif token in [13]:
                self.enterOuterAlt(localctx, 3)
                self.state = 46
                self.match(LudiiParser.NAME)
                pass
            elif token in [12]:
                self.enterOuterAlt(localctx, 4)
                self.state = 47
                self.simple_wildcard()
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


    class LstContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LBRACE(self):
            return self.getToken(LudiiParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(LudiiParser.RBRACE, 0)

        def argument(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(LudiiParser.ArgumentContext)
            else:
                return self.getTypedRuleContext(LudiiParser.ArgumentContext,i)


        def list_wildcard(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(LudiiParser.List_wildcardContext)
            else:
                return self.getTypedRuleContext(LudiiParser.List_wildcardContext,i)


        def getRuleIndex(self):
            return LudiiParser.RULE_lst

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLst" ):
                listener.enterLst(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLst" ):
                listener.exitLst(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLst" ):
                return visitor.visitLst(self)
            else:
                return visitor.visitChildren(self)




    def lst(self):

        localctx = LudiiParser.LstContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_lst)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 50
            self.match(LudiiParser.LBRACE)
            self.state = 55
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 14402) != 0):
                self.state = 53
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [1, 6, 12, 13]:
                    self.state = 51
                    self.argument()
                    pass
                elif token in [11]:
                    self.state = 52
                    self.list_wildcard()
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 57
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 58
            self.match(LudiiParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Simple_wildcardContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def WILDCARD(self):
            return self.getToken(LudiiParser.WILDCARD, 0)

        def getRuleIndex(self):
            return LudiiParser.RULE_simple_wildcard

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSimple_wildcard" ):
                listener.enterSimple_wildcard(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSimple_wildcard" ):
                listener.exitSimple_wildcard(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSimple_wildcard" ):
                return visitor.visitSimple_wildcard(self)
            else:
                return visitor.visitChildren(self)




    def simple_wildcard(self):

        localctx = LudiiParser.Simple_wildcardContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_simple_wildcard)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 60
            self.match(LudiiParser.WILDCARD)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class List_wildcardContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LIST_WILDCARD(self):
            return self.getToken(LudiiParser.LIST_WILDCARD, 0)

        def getRuleIndex(self):
            return LudiiParser.RULE_list_wildcard

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterList_wildcard" ):
                listener.enterList_wildcard(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitList_wildcard" ):
                listener.exitList_wildcard(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitList_wildcard" ):
                return visitor.visitList_wildcard(self)
            else:
                return visitor.visitChildren(self)




    def list_wildcard(self):

        localctx = LudiiParser.List_wildcardContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_list_wildcard)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 62
            self.match(LudiiParser.LIST_WILDCARD)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





