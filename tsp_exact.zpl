set V := { read "data/tsp8_avec_depot.txt" as "<1s>" comment "#" skip 1 };
set E := {<i,j> in V * V with i<j};
set P [ ] := powerset (V ) ;
set K := indexset (P ) ;

param px [V] := read "data/tsp8_avec_depot.txt" as "<1s> 2n" comment "#" skip 1  ;
param py [V] := read "data/tsp8_avec_depot.txt" as "<1s> 3n" comment "#" skip 1 ;

defnumb dist(a,b):= sqrt ((px[a]-px[b])*(px[a]-px[b]) + (py[a] -py[b])*(py[a] -py[b]));
var x[E] binary ;

minimize cost : sum <i,j > in E : dist(i,j) * x[i,j] ;

subto two_connected : forall <v> in V : sum <v,j > in E : x[v,j] + sum <i,v> in E : x[i,v]== 2;
subto no_subtour :
forall <k> in K with card (P[k]) > 2 and card(P[k] ) < card(V) : sum <i,j> in E with <i> in P[k] and <j> in P[k] : x[i,j] <= card(P[k]) -1;

#subto connect_origin : sum <i,j > in E : x[j,i] + sum <i,j > in E : x[i,j] == 1 ;

