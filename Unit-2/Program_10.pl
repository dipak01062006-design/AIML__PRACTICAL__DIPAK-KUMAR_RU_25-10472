% local peak at position 3, global peak at position 9
values([1,3,5,7,4,2,3,6,9,12,8]).

value(X, V) :- values(L), nth0(X, L, V).

neighbour(X, N) :-
    random_member(D, [-1, 1]),
    N0 is X + D,
    ( value(N0, _) -> N = N0 ; N = X ).

anneal(_, T, Best, Best) :- T < 0.01, !.
anneal(X, T, Best, Result) :-
    neighbour(X, N),
    value(X, V), value(N, VN), Delta is VN - V,
    ( (Delta > 0 ; random_float < exp(Delta / T)) -> Next = N ; Next = X ),
    value(Next, VNext), value(Best, VBest),
    ( VNext > VBest -> Best2 = Next ; Best2 = Best ),
    T2 is T * 0.99,
    anneal(Next, T2, Best2, Result).

hill(X, Best) :-
    value(X, V),
    ( (member(D, [-1, 1]), N is X + D, value(N, VN), VN > V)
      -> hill(N, Best) ; Best = X ).

compare_search(Start) :-
    hill(Start, H), value(H, HV),
    anneal(Start, 20.0, Start, S), value(S, SV),
    format("Hill Climbing: position ~w, value ~w~n", [H, HV]),
    format("Simulated Annealing: position ~w, value ~w~n", [S, SV]).