% Name: Prakash Kumar | Roll No: ERP:RU-25-10985
% Practical 9: Hill Climbing for a numerical optimisation problem
% Maximise f(x) = -(x-7)^2 + 50   for integer x in [0, 20]   (true maximum: x = 7, f = 50)
% Run:  swipl -q -f P09_hill_climbing.pl -t halt

f(X, V) :- V is -(X - 7) * (X - 7) + 50.

neighbour(X, Y) :- Y is X + 1, Y =< 20.
neighbour(X, Y) :- Y is X - 1, Y >= 0.

% best neighbour (steepest ascent)
best_neighbour(X, BestY, BestV) :-
    findall(V-Y, (neighbour(X, Y), f(Y, V)), L),
    max_member(BestV-BestY, L).

hill_climb(X, X, [X]) :-                       % stop: no better neighbour
    f(X, V), best_neighbour(X, _, BV), BV =< V, !.
hill_climb(X, Final, [X|Path]) :-
    best_neighbour(X, Y, _),
    hill_climb(Y, Final, Path).

main :-
    forall(member(Start, [0, 15, 20]),
           ( hill_climb(Start, X, Path), f(X, V),
             format("Start x=~w -> path ~w~n   Result: x=~w, f(x)=~w~n", [Start, Path, X, V]) )).
:- initialization(main).
