domains
    student, course = symbol

predicates
    nondeterm enrolled(student, course)
    nondeterm classmates(student, student)

clauses
    enrolled(amit, ai).
    enrolled(neha, ai).
    enrolled(ravi, dbms).
    enrolled(neha, dbms).

    classmates(X, Y) :-
        enrolled(X, C), enrolled(Y, C), X <> Y.

goal
    classmates(amit, Who).