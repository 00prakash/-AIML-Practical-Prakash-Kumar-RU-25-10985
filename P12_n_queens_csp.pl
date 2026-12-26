% Name: Prakash Kumar | Roll No: ERP:RU-25-10985
% Practical 12: N-Queens using backtracking (no two queens attack each other)
% Run:  swipl -q -f P12_n_queens_csp.pl -t halt
% A solution is a list Qs where the i-th element is the COLUMN of the queen in row i.

queens(N, Qs) :- numlist(1, N, Cols), place(N, Cols, Qs).

place(0, _, []) :- !.
place(K, Cols, [Q|Qs]) :-
    K1 is K - 1,
    place(K1, Cols, Qs),            % place the earlier rows first
    member(Q, Cols),                % try each column (backtracks on failure)
    safe(Q, Qs, 1).

% safe: different column and different diagonals from every earlier queen
safe(_, [], _).
safe(Q, [Q1|Qs], D) :-
    Q =\= Q1, Q =\= Q1 + D, Q =\= Q1 - D,
    D1 is D + 1, safe(Q, Qs, D1).

print_board(Qs) :-
    length(Qs, N),
    forall(member(Q, Qs),
           ( forall(between(1, N, C), ( C =:= Q -> write('Q ') ; write('. ') )), nl )).

main :-
    queens(8, Qs), format("First solution for 8 queens: ~w~n", [Qs]), print_board(Qs),
    forall(member(N, [4, 5, 6, 8]),
           ( findall(x, queens(N, _), L), length(L, Cnt),
             format("N = ~w -> ~w solutions~n", [N, Cnt]) )).
:- initialization(main).
