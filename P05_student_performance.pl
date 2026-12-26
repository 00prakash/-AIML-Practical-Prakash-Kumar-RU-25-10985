% Name: Prakash Kumar | Roll No: ERP:RU-25-10985
% Practical 5: Student Performance Analysis (topper / average / fail) using rules
% Run:  swipl -q -f P05_student_performance.pl -t halt

% marks(Student, M1, M2, M3)
marks(ravi,  92, 88, 95).
marks(priya, 78, 65, 70).
marks(amit,  35, 28, 40).
marks(neha,  85, 90, 82).
marks(karan, 55, 48, 60).
marks(simran,30, 45, 38).

average(S, Avg) :- marks(S, A, B, C), Avg is (A + B + C) / 3.
failed_subject(S) :- marks(S, A, B, C), \+ ( A >= 40, B >= 40, C >= 40 ).   % fails at least one subject (<40)

% Classification rules
category(S, topper)  :- average(S, Avg), Avg >= 85, \+ failed_subject(S).
category(S, fail)    :- failed_subject(S).
category(S, average) :- average(S, Avg), Avg < 85, \+ failed_subject(S).

report :-
    forall(marks(S, _, _, _),
           ( average(S, Avg), category(S, Cat),
             format("~w~t~10|avg = ~2f~t~25|~w~n", [S, Avg, Cat]) )).

main :-
    writeln('--- Student Report ---'), report,
    writeln('--- Toppers ---'),  forall(category(S, topper),  (write('  '), writeln(S))),
    writeln('--- Average ---'), forall(category(S, average), (write('  '), writeln(S))),
    writeln('--- Failed ---'),  forall(category(S, fail),    (write('  '), writeln(S))).
:- initialization(main).
