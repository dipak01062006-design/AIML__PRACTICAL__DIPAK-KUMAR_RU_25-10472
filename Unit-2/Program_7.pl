edge(s, a). edge(s, b). edge(a, c). edge(b, d). edge(c, g). edge(d, g).

h(s, 7). h(a, 6). h(b, 4). h(c, 3). h(d, 2). h(g, 0).

greedy(Start, Goal, Path) :-
    h(Start, H),
    search([H-[Start]], Goal, [], Rev),
    reverse(Rev, Path).

search([_-[Goal|T]|_], Goal, _, [Goal|T]) :- !.
search([_-[N|T]|Open], Goal, Closed, Result) :-
    findall(H-[Next, N|T],
            (edge(N, Next), \+ memberchk(Next, Closed), h(Next, H)),
            Children),
    append(Children, Open, All),
    keysort(All, Sorted),
    search(Sorted, Goal, [N|Closed], Result).