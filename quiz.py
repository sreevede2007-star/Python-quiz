print ('It is a simple quiz for children in the age group 5-12.There will be 5 questions.Answer the following questions one by one.Click enter to go to next question.One mark for each question.If you got 4/5 you passed the quiz.')
name=input('Enter your name : ')
age=int(input('Enter your age : '))
if(age<5 or age>12):
    print('Not eligible for your age')
    exit()
score=0
q1=input('First question : What is 80×5? Answer : ')
if(q1=='400'):
    score=score+1
    input('Excellent ! ')
else:
    input('Oops! Wrong answer')
q2=input('Second question : What is the chemical formula for water? Answer : ')
if(q2=='h20' or q2=='H₂O'):
    score=score+1
    input('Amazing !')
else:
    input('Oops! Wrong answer')    
q3=input('Third question : What is 15²? Answer : ')
if(q3=='225'):
    score=score+1
    input('Bravo !')
else:
    input('Oops! Wrong answer')
q4=input('Fourth question : What is the solid form of water? Answer : ')
if(q4=='Ice' or q4=='ice'):
    score=score+1
    input('You got it !')
else:
    input('Oops! Wrong answer')
q5=input('Fifth question : What is the main source of light and energy for earth? Answer : ')
if(q5=='Sun' or q5=='sun'):
    score=score+1
    input('Excellent !')
else:
    input('Oops! Wrong answer')
input ('You successfully completed the quiz.click enter to see your score')
print('Your score is ',score)
if(score >=4):
    print(name,'is brilliant! You passed the quiz')
else:
    print('Oops! Better luck next time.')