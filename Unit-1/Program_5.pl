marks(amit, 91).
marks(neha, 67).
marks(ravi, 32).
marks(sara, 85).

category(S, topper)  :- marks(S, M), M >= 80.
category(S, average) :- marks(S, M), M >= 40, M < 80.
category(S, fail)    :- marks(S, M), M < 40.