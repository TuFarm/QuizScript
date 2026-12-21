grammar Sample;

program: expression;

expression: expression (Add | Sub) term | term;

term: term (Mul | Div) factor | factor;

factor: Integer;

Add : '+';
Sub : '-';
Mul : '*';
Div : '/';

Integer: [0-9]+ ;

WS : [ \t\r\n]+ -> skip; // skip spaces, tabs, newlines
