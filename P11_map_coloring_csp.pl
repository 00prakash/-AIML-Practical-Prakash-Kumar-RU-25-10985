% Name: Prakash Kumar | Roll No: ERP:RU-25-10985
% Practical 11: Map Colouring as a CSP solved with backtracking
% Run:  swipl -q -f P11_map_coloring_csp.pl -t halt
%
% Variables : regions of Australia  | Domain : {red, green, blue}
% Constraint: adjacent regions must have different colours

variables([wa, nt, sa, q, nsw, v, t]).
domain([red, green, blue]).

adjacent(wa, nt).  adjacent(wa, sa).  adjacent(nt, sa).  adjacent(nt, q).
adjacent(sa, q).   adjacent(sa, nsw). adjacent(sa, v).   adjacent(q, nsw).
adjacent(nsw, v).
neighbours(X, Y) :- adjacent(X, Y) ; adjacent(Y, X).

% consistent(+Region, +Colour, +PartialAssignment)
consistent(R, C, Assigned) :- \+ ( member(R2-C, Assigned), neighbours(R, R2) ).

% Backtracking search: assign variables one at a time, undo (backtrack) on conflict
solve([], Assignment, Assignment).
solve([R|Rs], Acc, Solution) :-
    domain(D), member(C, D),
    consistent(R, C, Acc),
    solve(Rs, [R-C|Acc], Solution).

main :-
    variables(Vars),
    solve(Vars, [], S0), reverse(S0, S),
    writeln('First solution found by backtracking:'),
    forall(member(R-C, S), format("  ~w~t~8|= ~w~n", [R, C])),
    findall(x, solve(Vars, [], _), All), length(All, N),
    format("Total number of valid colourings: ~w~n", [N]).
:- initialization(main).
