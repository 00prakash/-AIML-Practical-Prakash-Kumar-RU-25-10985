% Name: Prakash Kumar | Roll No: ERP:RU-25-10985
% Practical 8: A* Search  -  f(n) = g(n) + h(n)
% Run:  swipl -q -f P08_a_star_search.pl -t halt
% Same graph as Practical 7 so results can be compared (h is admissible).

edge(s, a, 4). edge(s, b, 1). edge(a, g, 8).
edge(b, c, 1). edge(c, d, 1). edge(d, g, 2).
neighbor(X, Y, C) :- edge(X, Y, C) ; edge(Y, X, C).

h(s, 5). h(a, 1). h(b, 4). h(c, 3). h(d, 2). h(g, 0).

% Open list items:  F-G-ReversedPath
astar(Start, Goal, Path, Cost) :-
    h(Start, H),
    astar_loop([H-0-[Start]], Goal, [], RevPath, Cost),
    reverse(RevPath, Path).

astar_loop([_-G-[Goal|T]|_], Goal, _, [Goal|T], G) :- !.
astar_loop([_-G-[N|T]|Rest], Goal, Closed, Path, Cost) :-
    (   memberchk(N, Closed)
    ->  astar_loop(Rest, Goal, Closed, Path, Cost)
    ;   findall(F-G2-[M, N|T],
                ( neighbor(N, M, C), \+ memberchk(M, Closed),
                  G2 is G + C, h(M, H), F is G2 + H ),
                Children),
        append(Rest, Children, Open0),
        sort(Open0, Open),                          % lowest f first (ties by g)
        format("  expand ~w  (g=~w)   open = ~w~n", [N, G, Open]),
        astar_loop(Open, Goal, [N|Closed], Path, Cost)
    ).

main :-
    writeln('A* Search from s to g'),
    astar(s, g, Path, Cost),
    format("Optimal path : ~w~nTotal cost   : ~w~n", [Path, Cost]).
:- initialization(main).
