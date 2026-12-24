arithmetic(A, B) :-
    S is A + B, D is A - B, P is A * B,
    write(sum=S), nl, write(difference=D), nl, write(product=P), nl,
    ( B =\= 0 -> Q is A / B, write(quotient=Q), nl ; write('cannot divide by zero'), nl ).

factorial(0, 1).
factorial(N, F) :-
    N > 0, M is N - 1, factorial(M, F1), F is N * F1.

fib(0, 0).
fib(1, 1).
fib(N, F) :-
    N > 1, A is N - 1, B is N - 2,
    fib(A, F1), fib(B, F2), F is F1 + F2.

fib_series(N, L) :-
    Max is N - 1,
    findall(F, (between(0, Max, I), fib(I, F)), L).