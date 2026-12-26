% Name: Prakash Kumar | Roll No: ERP:RU-25-10985
% Practical 4: College Timetable Knowledge Base
% Run:  swipl -q -f P04_timetable_kb.pl -t halt

% teaches(Faculty, Subject)
teaches(dr_sharma, ai).        teaches(dr_sharma, ml).
teaches(prof_rao,  dbms).      teaches(prof_rao,  os).
teaches(dr_mehta,  networks).

% room(Subject, Classroom)
room(ai, 'A-101').  room(ml, 'A-102').  room(dbms, 'B-201').
room(os, 'B-202').  room(networks, 'C-301').

% slot(Subject, Day, Time)
slot(ai, mon, '9:00').   slot(ml, mon, '10:00').  slot(dbms, tue, '9:00').
slot(os, tue, '11:00').  slot(networks, wed, '9:00').  slot(ai, thu, '9:00').

% ---------- Rules ----------
faculty_room(F, R)  :- teaches(F, S), room(S, R).
faculty_day(F, D)   :- teaches(F, S), slot(S, D, _).
subject_schedule(S, D, T, R) :- slot(S, D, T), room(S, R).
% a clash: same faculty, same day, same time
clash(F, D, T) :- teaches(F, S1), teaches(F, S2), S1 @< S2, slot(S1, D, T), slot(S2, D, T).
free_faculty(D, T, F) :- teaches(F, _), \+ (teaches(F, S), slot(S, D, T)).

main :-
    writeln('Q1: Who teaches ai?'),
    forall(teaches(F, ai), (write('   '), writeln(F))),
    writeln('Q2: Subjects taught by dr_sharma:'),
    forall(teaches(dr_sharma, S), (write('   '), writeln(S))),
    writeln('Q3: Where is dbms held?'),
    forall(room(dbms, R), (write('   '), writeln(R))),
    writeln('Q4: Schedule of ai (day, time, room):'),
    forall(subject_schedule(ai, D, T, R), format("   ~w ~w in ~w~n", [D, T, R])),
    writeln('Q5: Days on which prof_rao teaches:'),
    setof(D, faculty_day(prof_rao, D), Days), format("   ~w~n", [Days]),
    writeln('Q6: Timetable clashes:'),
    ( clash(F, D, T) -> format("   Clash: ~w on ~w at ~w~n", [F, D, T]) ; writeln('   None') ),
    writeln('Q7: Faculty free on mon at 9:00:'),
    setof(F, free_faculty(mon, '9:00', F), Free),
    forall(member(F, Free), (write('   '), writeln(F))).
:- initialization(main).
