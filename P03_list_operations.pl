% Name: Prakash Kumar | Roll No: ERP:RU-25-10985
% Practical 3: append, reverse, member search and length of lists
% Run:  swipl -q -f P03_list_operations.pl -t halt
% (Own versions are named my_* to avoid clashing with SWI built-ins.)

my_append([], L, L).
my_append([H|T], L, [H|R]) :- my_append(T, L, R).

% naive reverse
my_reverse([], []).
my_reverse([H|T], R) :- my_reverse(T, RT), my_append(RT, [H], R).

% accumulator reverse (efficient)
rev_acc(L, R) :- rev_acc(L, [], R).
rev_acc([], A, A).
rev_acc([H|T], A, R) :- rev_acc(T, [H|A], R).

my_member(X, [X|_]).
my_member(X, [_|T]) :- my_member(X, T).

my_length([], 0).
my_length([_|T], N) :- my_length(T, N1), N is N1 + 1.

main :-
    my_append([1, 2, 3], [4, 5], A),          format("append([1,2,3],[4,5]) = ~w~n", [A]),
    my_reverse([a, b, c, d], R),              format("reverse([a,b,c,d])   = ~w~n", [R]),
    rev_acc([1, 2, 3, 4], R2),                format("reverse (accumulator)= ~w~n", [R2]),
    my_length([p, q, r, s, t], N),            format("length([p,q,r,s,t])  = ~w~n", [N]),
    ( my_member(c, [a, b, c]) -> writeln('member(c,[a,b,c])    = true') ; writeln('member = false') ),
    ( my_member(z, [a, b, c]) -> writeln('member(z,[a,b,c])    = true') ; writeln('member(z,[a,b,c])    = false') ),
    findall(X-Y, my_append(X, Y, [1, 2]), Splits),
    format("All splits of [1,2]  = ~w~n", [Splits]).
:- initialization(main).
