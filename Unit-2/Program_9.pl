% maximise f(x) = -(x-3)^2 + 9
f(X, Y) :- Y is -(X - 3) * (X - 3) + 9.

step(0.5).

hill(X, Best, Val) :-
    step(S), f(X, Y),
    L is X - S, R is X + S,
    f(L, YL), f(R, YR),
    ( YR > Y, YR >= YL -> hill(R, Best, Val)
    ; YL > Y           -> hill(L, Best, Val)
    ; Best = X, Val = Y ).