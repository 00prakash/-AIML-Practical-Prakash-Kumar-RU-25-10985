% Name: Prakash Kumar | Roll No: ERP:RU-25-10985
% Practical 6: Breadth-First Search - shortest path (fewest edges) in a graph
% Run:  swipl -q -f P06_bfs_shortest_path.pl -t halt
%
%        a --- b --- e
%        |     |     |
%        c --- d --- f --- g

edge(a, b). edge(a, c). edge(b, d). edge(b, e).
edge(c, d). edge(d, f). edge(e, f). edge(f, g).

connected(X, Y) :- edge(X, Y).
connected(X, Y) :- edge(Y, X).               % undirected graph

% bfs(Start, Goal, Path): the queue holds PATHS (each stored reversed, head = current node)
bfs(Start, Goal, Path) :-
    bfs_queue([[Start]], Goal, [Start], RevPath),
    reverse(RevPath, Path).

bfs_queue([[Goal|T]|_], Goal, _, [Goal|T]) :- !.
bfs_queue([[N|T]|Rest], Goal, Visited, Path) :-
    findall([M, N|T], (connected(N, M), \+ memberchk(M, Visited)), NewPaths),
    findall(M, member([M|_], NewPaths), NewNodes),
    append(Visited, NewNodes, Visited2),
    append(Rest, NewPaths, Queue),            % FIFO queue => breadth-first
    bfs_queue(Queue, Goal, Visited2, Path).

main :-
    forall(member(S-G, [a-g, c-e, b-g, a-a]),
           ( bfs(S, G, P) -> length(P, L), Edges is L - 1,
                 format("Shortest path ~w -> ~w : ~w  (~w edges)~n", [S, G, P, Edges])
           ; format("No path from ~w to ~w~n", [S, G]) )).
:- initialization(main).
