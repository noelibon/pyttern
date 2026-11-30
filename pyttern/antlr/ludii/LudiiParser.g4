parser grammar LudiiParser;

options {
    tokenVocab = LudiiLexer;
}

file_input: function* EOF;

function : LPAREN (NAME | simple_wildcard) args RPAREN ;
args : (named_argument | argument | list_wildcard)* ;
named_argument : NAME COLON argument;
argument: function | lst | NAME | simple_wildcard ;
lst: LBRACE (argument | list_wildcard)* RBRACE;

// Wildcards
simple_wildcard : WILDCARD ;
list_wildcard : LIST_WILDCARD ;
