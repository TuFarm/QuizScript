grammar QuizScript;

quiz     : 'quiz' STRING '{' stmt* '}' EOF ;
stmt     : let | repeat | question ;
let      : 'let' ID '=' expression ;
repeat   : 'repeat' expression '{' stmt* '}' ;
question : 'question' STRING 'point' expression '{' option+ '}' ;
option   : 'option' STRING correct? 'endline' ;
correct: 'correct';

// Chia tầng như Sample.g4 của lab: term nằm dưới expression nên * / tính trước + -
// Đệ quy trái (expression ... term) nên toán tử cùng mức kết hợp trái
expression : expression (Add | Sub) term | term ;
term       : term (Mul | Div) factor | factor ;
factor     : '(' expression ')' | NUM | call | ID ;
call       : ID '(' (expression (',' expression)*)? ')' ;

// Dùng cho phần bên trong ${...}
exprOnly : expression EOF ;

// Lexer: tên viết HOA
Add     : '+' ;
Sub     : '-' ;
Mul     : '*' ;
Div     : '/' ;
STRING  : '"' ( '\\' ["\\] | ~["\\\r\n] )* '"' ;   // ký tự escape | ký tự thường
NUM     : [0-9]+ ('.' [0-9]+)? ;                       // 2, 10, 0.5
ID      : [a-zA-Z_] [a-zA-Z0-9_]* ;                       // a, diem_1
COMMENT : '#' ~[\r\n]* -> skip ;
WS      : [\t\r\n ]+ -> skip ;