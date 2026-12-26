/* Name: Prakash Kumar | Roll No: ERP:RU-25-10985 */
/* Practical 4 (Visual Prolog 5.x console style) - College Timetable
   (Logic mirrors P04_timetable_kb.pl, which was tested in SWI-Prolog;
    this Visual Prolog version was not run here.) */

domains
    faculty, subject, room, day = symbol

predicates
    teaches(faculty, subject)
    room(subject, room)
    slot(subject, day, symbol)
    faculty_room(faculty, room)

clauses
    teaches(dr_sharma, ai).     teaches(dr_sharma, ml).
    teaches(prof_rao, dbms).    teaches(prof_rao, os).
    teaches(dr_mehta, networks).

    room(ai, a101).   room(ml, a102).   room(dbms, b201).
    room(os, b202).   room(networks, c301).

    slot(ai, mon, t9).    slot(ml, mon, t10).   slot(dbms, tue, t9).
    slot(os, tue, t11).   slot(networks, wed, t9).

    faculty_room(F, R) :- teaches(F, S), room(S, R).

goal
    write("Who teaches ai?"), nl,
    teaches(F, ai), write("  ", F), nl, fail.
