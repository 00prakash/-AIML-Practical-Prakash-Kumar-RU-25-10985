% Name: Prakash Kumar | Roll No: ERP:RU-25-10985
% Practical 10: Simulated Annealing vs plain Hill Climbing (escaping local optima)
% Run:  swipl -q -f P10_simulated_annealing.pl -t halt
%
% Landscape with several peaks, x = 0..20. Local maxima at x=4 (15), x=11 (20), x=16..17;
% the GLOBAL maximum is f(17) = 30.

landscape([3, 5, 8, 12, 15, 14, 10, 7, 9, 13, 17, 20, 18, 14, 11, 16, 22, 30, 27, 20, 15]).
f(X, V) :- landscape(L), nth0(X, L, V).
max_x(20).

neighbours(X, Ns) :- max_x(M), findall(Y, (member(D, [-1, 1]), Y is X + D, Y >= 0, Y =< M), Ns).

% ---------- Hill climbing ----------
hill_climb(X, Final) :-
    neighbours(X, Ns), f(X, V),
    findall(NV-N, (member(N, Ns), f(N, NV)), L), max_member(BV-BN, L),
    (   BV > V -> hill_climb(BN, Final) ; Final = X ).

% ---------- Simulated annealing ----------
% sa(+X, +T, +Cooling, +Tmin, +BestSoFar, -Best)
sa(_, T, _, Tmin, Best, Best) :- T < Tmin, !.
sa(X, T, Cool, Tmin, Best0, Best) :-
    neighbours(X, Ns), random_member(Y, Ns),
    f(X, V), f(Y, NV), Delta is NV - V,
    (   ( Delta > 0 ; random(R), R < exp(Delta / T) ) -> X2 = Y ; X2 = X ),
    f(X2, V2), f(Best0, BV),
    ( V2 > BV -> Best1 = X2 ; Best1 = Best0 ),
    T2 is T * Cool,
    sa(X2, T2, Cool, Tmin, Best1, Best).

simulated_annealing(Start, Best) :- sa(Start, 10.0, 0.995, 0.05, Start, Best).

main :-
    set_random(seed(7)),
    f(17, Gmax),
    format("Global maximum is f(17) = ~w~n~n", [Gmax]),
    hill_climb(0, HC), f(HC, HV),
    format("Hill Climbing from x=0  -> stuck at x=~w, f=~w (local maximum)~n", [HC, HV]),
    simulated_annealing(0, SA), f(SA, SV),
    format("Simulated Annealing from x=0 -> best x=~w, f=~w~n~n", [SA, SV]),
    Runs = 50,
    findall(x, (between(1, Runs, _), simulated_annealing(0, B), f(B, 30)), Hits),
    length(Hits, SAHits),
    findall(x, (between(0, 20, S), hill_climb(S, B), f(B, 30)), HCHits),
    length(HCHits, HCCount),
    format("Over ~w SA runs (start x=0): reached the global maximum ~w times~n", [Runs, SAHits]),
    format("Hill Climbing from all 21 start points: reached the global maximum ~w times~n", [HCCount]),
    writeln('Conclusion: SA accepts worse moves early (high temperature), so it can escape local optima.').
:- initialization(main).
