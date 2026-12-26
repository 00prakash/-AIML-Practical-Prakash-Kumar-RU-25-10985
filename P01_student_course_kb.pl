% Name: Prakash Kumar | Roll No: ERP:RU-25-10985
% Practical 1: Simple Knowledge Base (Student-Course Database)
% Run:  swipl -q -f P01_student_course_kb.pl -t halt     (SWI-Prolog)
% Core structure: FACTS (data), RULES (clauses), GOALS (queries).

% ---------- FACTS ----------
student(ravi).   student(priya).  student(amit).  student(neha).
course(cs101, 'Introduction to AI').
course(cs102, 'Data Structures').
course(cs103, 'Database Systems').

enrolled(ravi,  cs101).   enrolled(ravi,  cs102).
enrolled(priya, cs101).   enrolled(priya, cs103).
enrolled(amit,  cs102).
likes(ravi, ai).   likes(priya, ai).   likes(priya, databases).   likes(amit, programming).

% ---------- RULES ----------
classmates(X, Y) :- enrolled(X, C), enrolled(Y, C), X \= Y.
takes_course_named(S, Name) :- enrolled(S, C), course(C, Name).
same_interest(X, Y) :- likes(X, T), likes(Y, T), X \= Y.
unenrolled(S) :- student(S), \+ enrolled(S, _).

% ---------- GOALS (queries) ----------
main :-
    writeln('Goal 1: Who is enrolled in cs101?'),
    forall(enrolled(S, cs101), (write('  '), writeln(S))),
    writeln('Goal 2: Courses taken by ravi:'),
    forall(takes_course_named(ravi, N), (write('  '), writeln(N))),
    writeln('Goal 3: Classmates of priya:'),
    forall(classmates(priya, X), (write('  '), writeln(X))),
    writeln('Goal 4: Students with the same interest as ravi:'),
    forall(same_interest(ravi, X), (write('  '), writeln(X))),
    writeln('Goal 5: Students not enrolled anywhere:'),
    forall(unenrolled(S), (write('  '), writeln(S))),
    ( enrolled(amit, cs101) -> writeln('Goal 6: amit is in cs101')
    ; writeln('Goal 6: amit is NOT in cs101') ).
:- initialization(main).
