color(red). color(green). color(blue).

map_color(WA, NT, SA, Q, NSW, V, T) :-
    color(WA), color(NT), WA \= NT,
    color(SA), SA \= WA, SA \= NT,
    color(Q), Q \= NT, Q \= SA,
    color(NSW), NSW \= SA, NSW \= Q,
    color(V), V \= SA, V \= NSW,
    color(T).