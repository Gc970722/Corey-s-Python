import random;

greetings=['Hello' , 'Hi', 'Hey', 'Namstey!', 'Vannakkam!']
deck = list(range(1,53))

val_01 = random.random();
val_02 = random.uniform(1,10);
val_03 = random.randint(1,6);
val_04 = random.choices(greetings,weights=[10,5,5.5,50,20], k = 10);
random.shuffle(deck);

hand =  random.sample(deck, k = 5)


print(val_01)
print(val_02)
print(val_03)
print(val_04)
print(deck)
print(hand)
