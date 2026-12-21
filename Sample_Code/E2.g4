grammar E2;

program: expression;

expression: expression (Add | Sub) term | term;

term: term (Mul | Div) power | power;

power: factor (Pow power)?;

factor: Integer;

Add : '+';
Sub : '-';
Mul : '*';
Div : '/';
Pow : '^';
Integer: [0-9]+ ;

WS : [ \t\r\n]+ -> skip; // skip spaces, tabs, newlines