% Name: Prakash Kumar | Roll No: ERP:RU-25-10985
% Practical 2: Arithmetic operations, Factorial and Fibonacci using recursion
% Run:  swipl -q -f P02_arithmetic_fact_fib.pl -t halt

arithmetic(X, Y) :-
    Sum is X + Y,   Diff is X - Y,   Prod is X * Y,
    Quot is X / Y,  IntDiv is X // Y, Mod is X mod Y,  Pow is X ** 2,
    format("~w + ~w = ~w~n", [X, Y, Sum]),
    format("~w - ~w = ~w~n", [X, Y, Diff]),
    format("~w * ~w = ~w~n", [X, Y, Prod]),
    format("~w / ~w = ~w~n", [X, Y, Quot]),
    format("~w // ~w = ~w (integer division)~n", [X, Y, IntDiv]),
    format("~w mod ~w = ~w~n", [X, Y, Mod]),
    format("~w ** 2 = ~w~n", [X, Pow]).

% factorial(N, F): base case 0! = 1, recursive case N! = N * (N-1)!
factorial(0, 1) :- !.
factorial(N, F) :- N > 0, N1 is N - 1, factorial(N1, F1), F is N * F1.

% fib(N, F): F0 = 0, F1 = 1, Fn = Fn-1 + Fn-2
fib(0, 0) :- !.
fib(1, 1) :- !.
fib(N, F) :- N > 1, N1 is N - 1, N2 is N - 2, fib(N1, F1), fib(N2, F2), F is F1 + F2.

fib_series(N) :- N1 is N - 1, forall(between(0, N1, I), (fib(I, F), write(F), write(' '))), nl.

main :-
    writeln('--- Arithmetic (17, 5) ---'), arithmetic(17, 5),
    writeln('--- Factorial ---'),
    forall(member(N, [0, 1, 5, 10]), (factorial(N, F), format("~w! = ~w~n", [N, F]))),
    writeln('--- First 12 Fibonacci numbers ---'), fib_series(12).
:- initialization(main).
