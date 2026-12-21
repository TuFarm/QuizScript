grammar QuizScript;

// QuizScript grammar. Owner: Tuấn Tú.
// After editing: python run.py gen, then commit quizscript/generated/.

// TODO(T2): parser rules for the MUST tier (quiz, question, option).
//   Hint (plan, "Cú pháp QuizScript v1"): the syntax and rule names to support.
//   Hint (lecturer's Sample_Code/Sample.g4): parser rules in lowercase, `program: expression;`.

// TODO(T2): lexer rules.
//   Hint (lecturer's Sample_Code/Sample.g4): named tokens like `Add : '+';`,
//   and `WS : [ \t\r\n]+ -> skip;` to ignore whitespace.
//   Hint (plan, "Quy tắc ngôn ngữ"): keywords, STRING with \" and \\, # comments.

// TODO(T5): SHOULD tier - let, repeat, expressions with precedence, function call,
//   and a rule to parse the expression inside ${...}.
//   Hint (lecturer's Sample_Code/E2.g4): precedence with layered rules
//   `expression: expression (Add | Sub) term | term;` -> term -> factor.
