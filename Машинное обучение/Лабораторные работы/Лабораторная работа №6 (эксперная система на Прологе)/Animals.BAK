
facts
  xpositive(string)
  xnegative(string)

predicates
   nondeterm animal(string) 
   nondeterm it(string)
   nondeterm ask(string,string)
   nondeterm remember(string,string)
   nondeterm positive(string)
   nondeterm negative(string)
   clear_facts 
   run 

clauses
 
/* Интерфейс пользователя */
 
  positive(X):- xpositive(X),!. 
  positive(X):- not(xnegative(X)), ask(X,yes),!.

  negative(X):- xnegative(X),!.
  negative(X):- not(xpositive(X)), ask(X,no),!.

  ask(X,yes):-
	write("Животное ", X, "?  "),
	readln(S),
	remember(X,S),
  	S="yes".

  ask(X,no):-
	write("Животное ", X, "?  "),
	readln(S),
        remember(X,S),
  	S="no".
  	
  remember(X,yes):-asserta(xpositive(X)).
  remember(X,no):-asserta(xnegative(X)).
  
  clear_facts:-
	retractall(xpositive(_)),
        retractall(xnegative(_)).

  run:-
        nl,write("* * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * *"),
        nl,write("*                          ЭКСПЕРТНАЯ СИСТЕМА                            *"),
  	nl,write("*                          Определяет животное                                 *"),
   	nl,write("*----------------------------------------------------------------------------------------------*"),
   	nl,write("*              Пожалуйста, ответьте на утверждения               *"),
   	nl,write("*                             в форме 'yes' или  'no'                          *"),
   	nl,write("* * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * *"),
   	nl,nl,  
	animal(X),!,
	write("Возможно, ваше животное - ",X),
	nl,
	clear_facts.
	
  run:- write("Невозможно, определить ваше животное"), nl, clear_facts.
 
/* Правила базы знаний */
 
  animal("гепард"):-			
	it("млекопитающее"),	
	it("хищник"),
	positive("имеет рыжевато-коричневый цвет"),
	positive("имеет темные пятна").

  animal("тигр"):-
	it("млекопитающее"),
	it("хищник"),
	positive("имеет рыжевато-коричневый цвет"),
	positive("имеет черные полосы").

  animal("жираф"):-
        it("млекопитающее"),
	it("копытное"),
	positive("имеет длинную шею"),
	positive("имеет длинные ноги"),
	positive("имеет темные пятна").

  animal("зебра"):-
        it("млекопитающее"),
	it("копытное"),
	positive("имеет черные полосы").

  animal("страус"):-
	it("птица"),
	negative("может летать"),
	positive("имеет длинную шею"),
	positive("имеет длинные ноги").

  animal("пингвин"):-
	it("птица"),
	negative("может летать"),
	positive("может плавать"),
	positive("имеет черно-белый окрас").

  animal("альбатрос"):-
	it("птица"),	
	positive("может летать"),
	positive("имеет большой клюв").

  it("млекопитающее"):-
	positive("имеет шерсть"),
	positive("может давать молоко").

  it("птица"):-
	positive("имеет перья"),
	positive("может откладывать яйца").

  it("хищник"):-
	positive("может есть мясо"),
	positive("имеет клыки"),
	positive("имеет когти"),	
        positive("имеет направленные вперед глаза ").

  it("копытное"):-	
	positive("имеет копыта"),
	positive("является жвачным").

goal
  run.