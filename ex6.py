% --- Calculator Operations ---
calculate(1, A, B, R) :- R is A + B.
calculate(2, A, B, R) :- R is A - B.
calculate(3, A, B, R) :- R is A * B.

% Handle Division by Zero
calculate(4, _, 0, _) :-
    write('Error: Division by zero is not allowed!'), nl, !, fail.
calculate(4, A, B, R) :- R is A / B.

% Handle Modulus by Zero
calculate(5, _, 0, _) :-
    write('Error: Modulus by zero is not allowed!'), nl, !, fail.
calculate(5, A, B, R) :- R is A mod B.

% --- Main Menu ---
menu :-
    nl, write('----- Sample Calculator -----'), nl,
    write('1. Addition'), nl,
    write('2. Subtraction'), nl,
    write('3. Multiplication'), nl,
    write('4. Division'), nl,
    write('5. Modulus'), nl,
    write('6. Exit'), nl,
    write('Enter your choice: '),
    read(Choice),
    process(Choice).

% --- Process Logic ---
% Exit case
process(6) :-
    write('Exiting calculator...'), nl, !.

% Arithmetic cases (1-5)
process(Choice) :-
    member(Choice, [1, 2, 3, 4, 5]),
    write('Enter first number: '), read(A),
    write('Enter second number: '), read(B),
    (   calculate(Choice, A, B, Result)
    ->  write('Result = '), write(Result), nl
    ;   true % This handles the 'fail' from division by zero without crashing
    ),
    menu.

% Invalid input case
process(_) :-
    write('Invalid choice! Please try again.'), nl,
    menu.
?- menu.

----- Sample Calculator -----
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Modulus
6. Exit
Enter your choice: 1
|: .
Enter first number: |: 1.
Enter second number: |: 2.
Result = 3
% --- Member Check ---
member(X, [X|_]).
member(X, [_|T]) :- member(X, T).

% --- Union ---
union([], L, L).
union([H|T], L, R) :-
    member(H, L), !,
    union(T, L, R).
union([H|T], L, [H|R]) :-
    union(T, L, R).

% --- Intersection ---
intersection([], _, []).
intersection([H|T], L, [H|R]) :-
    member(H, L), !,
    intersection(T, L, R).
intersection([_|T], L, R) :-
    intersection(T, L, R).

% --- Difference (L1 - L2) ---
difference([], _, []).
difference([H|T], L, R) :-
    member(H, L), !,
    difference(T, L, R).
difference([H|T], L, [H|R]) :-
    difference(T, L, R).

% --- Subset ---
subset([], _).
subset([H|T], L) :-
    member(H, L),
    subset(T, L).

% --- Is Equivalent ---
isequivalent(L1, L2) :-
    subset(L1, L2),
    subset(L2, L1).

% --- Cardinality ---
cardinality([], 0).
cardinality([_|T], C) :-
    cardinality(T, TC),
    C is TC + 1.

% --- Menu Driven System ---
start :- menu.

menu :-
    nl, write('--- Set Operations Menu ---'), nl,
    write('1. Union'), nl,
    write('2. Intersection'), nl,
    write('3. Difference (L1 - L2)'), nl,
    write('4. Member Check'), nl,
    write('5. Subset Check'), nl,
    write('6. Equality Check'), nl,
    write('7. Cardinality'), nl,
    write('8. Exit'), nl,
    write('Enter choice: '), read(Choice),
    exec(Choice).

% Exit condition
exec(8) :- write('Exiting...'), !.
exec(Choice) :-
    process(Choice),
    menu.

% Process logic for each menu option
process(1) :-
    write('List 1: '), read(L1),
    write('List 2: '), read(L2),
    union(L1, L2, R), write('Result: '), write(R), nl.
process(2) :-
    write('List 1: '), read(L1), write('List 2: '), read(L2),
    intersection(L1, L2, R), write('Result: '), write(R), nl.
process(3) :-
    write('List 1: '), read(L1), write('List 2: '), read(L2),
    difference(L1, L2, R), write('Result: '), write(R), nl.
process(4) :-
    write('Element: '), read(X), write('List: '), read(L),
    (member(X, L) -> write('Yes'); write('No')), nl.
process(5) :-
    write('Sub: '), read(L1), write('Main: '), read(L2),
    (subset(L1, L2) -> write('Yes'); write('No')), nl.
process(6) :-
    write('List 1: '), read(L1), write('List 2: '), read(L2),
    (isequivalent(L1, L2) -> write('Yes'); write('No')), nl.
process(7) :-
    write('List: '), read(L1),
    cardinality(L1, C), write('Cardinality: '), write(C), nl.
process(_) :- write('Invalid choice!'), nl.

?- menu.

--- Set Operations Menu ---
1. Union
2. Intersection
3. Difference (L1 - L2)
4. Member Check
5. Subset Check
6. Equality Check
7. Cardinality
8. Exit
Enter choice: 7.
List: |: [1,2,3].
Cardinality: 3
% --- Facts ---
food(apple).                              % Apples are food
food(chicken).                            % Chickens are food
eats(ajay, peanuts).                      % Ajay eats peanuts
alive(ajay).                              % Ajay is alive

% --- Rules ---
% Rule 1: Ravi likes all kinds of food
likes(ravi, X) :-
    food(X).

% Rule 2: Anything anyone eats and is still alive is food
food(X) :-
    eats(Y, X),
    alive(Y).

% Rule 3: Rita eats everything that Ajay eats
eats(rita, X) :-
    eats(ajay, X).
?- likes(ravi,peanuts).
true .

?- likes(ravi,icecream).
false.
% =================================================================
% NEHRU-GANDHI FAMILY TREE - FULL RELATIONSHIP FINDER
% =================================================================

% --- 1. GENDER FACTS ---
male(motilal_nehru).
male(jawaharlal_nehru).
male(feroze_gandhi).
male(rajiv_gandhi).
male(sanjay_gandhi).
male(rahul_gandhi).
male(varun_gandhi).

female(swarup_rani).
female(kamala_nehru).
female(indira_gandhi).
female(sonia_gandhi).
female(maneka_gandhi).
female(priyanka_gandhi).

% --- 2. PARENTAGE FACTS ---
parent(motilal_nehru, jawaharlal_nehru).
parent(swarup_rani, jawaharlal_nehru).

parent(jawaharlal_nehru, indira_gandhi).
parent(kamala_nehru, indira_gandhi).

parent(feroze_gandhi, rajiv_gandhi).
parent(feroze_gandhi, sanjay_gandhi).
parent(indira_gandhi, rajiv_gandhi).
parent(indira_gandhi, sanjay_gandhi).

parent(rajiv_gandhi, rahul_gandhi).
parent(rajiv_gandhi, priyanka_gandhi).
parent(sonia_gandhi, rahul_gandhi).
parent(sonia_gandhi, priyanka_gandhi).

parent(sanjay_gandhi, varun_gandhi).
parent(maneka_gandhi, varun_gandhi).

% --- 3. LOGICAL RULES ---
father(F, C) :- male(F), parent(F, C).
mother(M, C) :- female(M), parent(M, C).

% Siblings share at least one parent and are not the same person
sibling(X, Y) :- parent(P, X), parent(P, Y), X \= Y.

grandparent(GP, GC) :- parent(GP, P), parent(P, GC).
grandfather(GF, GC) :- male(GF), grandparent(GF, GC).
grandmother(GM, GC) :- female(GM), grandparent(GM, GC).

% Great-Grandparents
great_grandparent(GGP, GGC) :- parent(GGP, GP), grandparent(GP, GGC).

% Uncles and Aunts (Siblings of parents)
uncle_aunt(UA, N) :- sibling(UA, P), parent(P, N).

% Cousins (Children of siblings)
cousin(C1, C2) :- parent(P1, C1), parent(P2, C2), sibling(P1, P2).

% --- 4. THE RELATIONSHIP FINDER ---
% Maps logic to readable strings

relationship(X, Y, 'Father') :- father(X, Y).
relationship(X, Y, 'Mother') :- mother(X, Y).
relationship(X, Y, 'Son') :- parent(Y, X), male(X).
relationship(X, Y, 'Daughter') :- parent(Y, X), female(X).
relationship(X, Y, 'Brother') :- sibling(X, Y), male(X).
relationship(X, Y, 'Sister') :- sibling(X, Y), female(X).
relationship(X, Y, 'Grandfather') :- grandfather(X, Y).
relationship(X, Y, 'Grandmother') :- grandmother(X, Y).
relationship(X, Y, 'Grandson') :- grandparent(Y, X), male(X).
relationship(X, Y, 'Granddaughter') :- grandparent(Y, X), female(X).
relationship(X, Y, 'Uncle') :- uncle_aunt(X, Y), male(X).
relationship(X, Y, 'Aunt') :- uncle_aunt(X, Y), female(X).
relationship(X, Y, 'Nephew') :- uncle_aunt(Y, X), male(X).
relationship(X, Y, 'Niece') :- uncle_aunt(Y, X), female(X).
relationship(X, Y, 'Cousin') :- cousin(X, Y).
relationship(X, Y, 'Great-Grandfather') :- great_grandparent(X, Y), male(X).
relationship(X, Y, 'Great-Grandmother') :- great_grandparent(X, Y), female(X).

% --- 5. THE USER INTERFACE RULE ---
% Use this for the "Sentence" style or "No relation" check.

find_rel(P1, P2) :-
    relationship(P1, P2, Relation),
    format('~w is the ~w of ~w.~n', [P1, Relation, P2]), !.

find_rel(_, _) :-
    write('No direct relationship found in this database.'), nl.
?- find_rel(rajiv_gandhi, rahul_gandhi).
rajiv_gandhi is the Father of rahul_gandhi.
true.

?-  find_rel(rahul_gandhi, varun_gandhi).
rahul_gandhi is the Cousin of varun_gandhi.
true.

?-  relationship(Who, priyanka_gandhi, 'Grandfather').
Who = feroze_gandhi .

?- sibling(sanjay_gandhi, X).
X = rajiv_gandhi .

?- find_rel(rajiv_gandhi, varun_gandhi).
rajiv_gandhi is the Uncle of varun_gandhi.
true.