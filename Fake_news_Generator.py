#1- import random module
import random

#2- create subjects

subjects= ['Shah Rukh Khan','Salman Khan','Virat Kohli','Rohit Sharma',
           'Narendra Modi', 'Amitab Bachchan','Alia Bhat','Deepika Padukone',
           'Elon Musk','Bill Gates','Crisitiano Ronaldo','Lionel Messi','NASA',
           'ISRO','GOOGLE','a group of Monkeys','Two Donkeys','some cows','Gen G cats',
           'Dogesh Bhai','My friend','My Parents','Our College Teachers']


#3- create actions

actions=['Opens a chai shop', 'Starts selling pani puri','Becomes a magician',
        'Gets lost in mall','challenges a monkey to a race','wins a samosa eating contest',
        'Dances in the rain for 10 hours','Accidentally becomes a superhero',
        'Opens a school for a cats','teaches aliens how to make chai','starts a pillow fight championship','Travels to Moon on a bicycle',
        'Opens a restaurant on Mars','challenges the dinosaur to craicket',
        'Marries a patato','Beacomes the King of Mosquitoes','satrs a dance class for cows','get arrested by penguins',
        'teaches fish how to fly', 'oepns a hotel foe mosquitoes','Launches a rocket powerd by samosas',
        'opens a fashion show for goats','starts cricket team with monkeys','starts a youtube channel for cows',
        'hires squirrels as security guards','challenges an elephant to hide-and-seek','open barber shop for lion','starts a gym for snails']


#4 create places

places=[
    ' in india','in mumbai','in Bengaluru','in Kolkata','at tea stall','at a wedding',
    'at the airport','in the kitchen','in the classroom','in a swimming pool','in bhoot bangla','in dinosaur park',
    'at the zoo','at a shopping mall','at police station','at a movie theater','at cricket stadium','at pizza shop',
    'at the buss stop','at railway station','in the desert','in the middele of the road','in a giant pizza','in banana factory','in icecream shop',
    'in a secret tunnel','in wonderland','in a giant balloon','in a ufo','at the office','at a magic show']
while True:
    subject = random.choice(subjects)

    action = random.choice(actions)

    place = random.choice(places)

    headline = f'BREAKING NEWS: {subject} {action} {place} '
    print('\n '+headline)


    user_input = input ('\n Do you want another headline ? (yes/no)').strip().lower()
    if user_input == 'no':
        break

#print goodbye message
print("\nThanks for using the Fake News Headline Generator . Have a fun day😊😊")
