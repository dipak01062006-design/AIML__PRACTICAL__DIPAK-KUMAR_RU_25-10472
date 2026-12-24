edge(s, a, 1). edge(s, b, 4). edge(a, b, 2). edge(a, c, 5).
edge(b, c, 2). edge(c, g, 3). edge(a, g, 12).

h(s, 7). h(a, 6). h(b, 4). h(c, 2). h(g, 0).

astar(Start, Goal, Path, Cost) :-
    h(Start, H),
    search([node(H, 0, [Start])], Goal, Rev, Cost),
    reverse(Rev, Path).

% open list is sorted by F = G + H
search([node(_, G, [Goal|T])|_], Goal, [Goal|T], G) :- !.
search([node(_, G, [N|T])|Open], Goal, Path, Cost) :-
    findall(node(F, G2, [Next, N|T]),
            (edge(N, Next, C), \+ memberchk(Next, [N|T]),
             G2 is G + C, h(Next, H), F is G2 + H),
            Children),
    append(Children, Open, All),
    sort(0, @=<, All, Sorted),
    search(Sorted, Goal, Path, Cost).