grammar QuizScript;

quiz     : 'quiz' STRING '{' stmt* '}' EOF ;
stmt     : let | repeat | question ;
let      : 'let' ID '=' expr ;
repeat   : 'repeat' expr '{' stmt* '}' ;
question : 'question' STRING 'point' expr '{' option+ '}' ;
option   : 'option' STRING correct? 'endline' ;
correct: 'correct';

// Đặt trên = ưu tiên cao hơn; toán tử cùng dòng kết hợp trái
expr     : expr op=('*' | '/') expr   # MulDiv
         | expr op=('+' | '-') expr   # AddSub
         | '(' expr ')'               # Parens
         | NUM                        # Number
         | ID '(' (expr (',' expr)*)? ')'   # FuncCall
         | ID                         # Variable
         ;

// Dùng cho phần bên trong ${...}
exprOnly : expr EOF ;

// Lexer: tên viết HOA
STRING  : '"' ( '\\' ["\\] | ~["\\\r\n] )* '"' ;   // ký tự escape | ký tự thường
NUM     : [0-9]+ ('.' [0-9]+)? ;                       // 2, 10, 0.5
ID      : [a-zA-Z_] [a-zA-Z0-9_]* ;                       // a, diem_1
COMMENT : '#' ~[\r\n]* -> skip ;
WS      : [\t\r\n ]+ -> skip ;