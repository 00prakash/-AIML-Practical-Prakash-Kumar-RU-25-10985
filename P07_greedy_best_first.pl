% Name: Prakash Kumar | Roll No: ERP:RU-25-10985
% Practical 7: Greedy Best-First Search (expands the node with the SMALLEST heuristic h(n))
% Run:  swipl -q -f P07_greedy_best_first.pl -t halt
%
% Graph (edge costs):  s-a:4  s-b:1  a-g:8  b-c:1  c-d:1  d-g:2
% Straight-line style heuristic h(n) = estimated distance to goal g

edge(s, a, 4). edge(s, b, 1). edge(a, g, 8).
edge(b, c, 1). edge(c, d, 1). edge(d, g, 2).
neighbor(X, Y, C) :- edge(X, Y, C) ; edge(Y, X, C).

h(s, 5). h(a, 1). h(b, 4). h(c, 3). h(d, 2). h(g, 0).

greedy(Start, Goal, Path) :-
    h(Start, H),
    greedy_loop([H-[Start]], Goal, [], RevPath),
    reverse(RevPath, Path).

greedy_loop([_-[Goal|T]|_], Goal, _, [Goal|T]) :- !.
greedy_loop([_-[N|T]|Rest], Goal, Closed, Path) :-
    findall(H-[M, N|T],
            ( neighbor(N, M, _), \+ memberchk(M, [N|Closed]), h(M, H) ),
            Children),
    append(Rest, Children, Open0),
    keysort(Open0, Open),                       % order by h(n) only (ignores path cost)
    format("  expand ~w   open = ~w~n", [N, Open]),
    greedy_loop(Open, Goal, [N|Closed], Path).

path_cost([_], 0).
path_cost([A, B|T], C) :- neighbor(A, B, C1), path_cost([B|T], C2), C is C1 + C2.

main :-
    writeln('Greedy Best-First Search from s to g'),
    greedy(s, g, P), path_cost(P, C),
    format("Path found : ~w~nPath cost  : ~w~n", [P, C]),
    writeln('(Greedy follows the lowest h, so it is fast but NOT guaranteed optimal: optimal cost is 5 via s-b-c-d-g)').
:- initialization(main).
