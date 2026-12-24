domains
    faculty, subject, room, day = symbol

predicates
    nondeterm lecture(faculty, subject, room, day)
    nondeterm teaches(faculty, subject)
    nondeterm uses_room(faculty, room)

clauses
    lecture(sharma, ai, r101, monday).
    lecture(verma, dbms, r102, monday).
    lecture(khan, maths, r101, tuesday).
    lecture(sharma, ml, lab1, wednesday).

    teaches(F, S) :- lecture(F, S, _, _).
    uses_room(F, R) :- lecture(F, _, R, _).

goal
    teaches(sharma, Subject).