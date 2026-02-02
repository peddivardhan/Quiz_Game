#Quiz game
file_name="high_score.txt"
score=0
high_score=0
#load high score
def load_high_score():
    global high_score
    try:
        file=open(file_name,"r")                #open file in read mode
        high_score=int(file.read())
        file.close()
    except:
        pass
#save high score
def save_high_score():
    file=open(file_name,"w")                    #open the file in write mode
    file.write(str(high_score))
    file.close()
    
def play_quiz():
    global score
    questions=["what is output of (2+3)?","which datatype stores true/false?","which key word is used to fetch global variable in the function"]
    answers=["5","bool","global"]
    for i in range(len(questions)):
        print("\nQ.",questions[i])
        user_answers=input("your answer:")
        if user_answers == answers[i]:
            score=score+1
            print("Correct")
        else:
            print("Inncorrect answer")
        

#main program
def main():
    global high_score #global allows updating same high score
    load_high_score()  #loading previous high score
    name=input("Enter your name:") #ask the player name
    play_quiz()         #start quiz
    print("\nquiz over")
    print(name,"your score is :",score)    #print the final score
    if score>high_score:        #compare score with high score
        high_score=score
        save_high_score()
    else:
        print("high score is :",high_score)
main()

              
    
    
        
        
        
