/* Name: Prakash Kumar | Roll No: ERP:RU-25-10985 */
/* Practical 1 (Visual Prolog 5.x console style) - Student-Course Knowledge Base
   NOTE: classic 4-section layout: DOMAINS / PREDICATES / CLAUSES / GOAL.
   Create a new project (Console, Strict off) in Visual Prolog 5.2 and paste this in.
   (The SWI-Prolog version in P01_student_course_kb.pl was tested; this file
    follows the same logic but was not run in Visual Prolog here.) */

domains
    student, course = symbol

predicates
    enrolled(student, course)
    course_name(course, string)
    classmates(student, student)

clauses
    enrolled(ravi,  cs101).
    enrolled(ravi,  cs102).
    enrolled(priya, cs101).
    enrolled(priya, cs103).
    enrolled(amit,  cs102).

    course_name(cs101, "Introduction to AI").
    course_name(cs102, "Data Structures").
    course_name(cs103, "Database Systems").

    classmates(X, Y) :- enrolled(X, C), enrolled(Y, C), X <> Y.

goal
    write("Students in cs101:"), nl,
    enrolled(S, cs101), write("  ", S), nl, fail.
