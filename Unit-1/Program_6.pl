edge(a, b). edge(a, c). edge(b, d). edge(c, e). edge(d, g). edge(e, f). edge(f, g).

connected(X, Y) :- edge(X, Y) ; edge(Y, X).

bfs(Start, Goal, Path) :-
    search([[Start]], Goal, Rev),
    reverse(Rev, Path).

search([[Goal|T]|_], Goal, [Goal|T]) :- !.
search([[N|T]|Queue], Goal, Result) :-
    findall([Next, N|T],
            (connected(N, Next), \+ memberchk(Next, [N|T])),
            New),
    append(Queue, New, Queue2),
    search(Queue2, Goal, Result).