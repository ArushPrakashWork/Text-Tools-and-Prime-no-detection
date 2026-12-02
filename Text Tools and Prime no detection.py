print("Welcome User!")
sentence= input("Please type in a sentence down here:\n ")
list_of_words= sentence.split()
number= int(input("Hey why don't you put down any number you like below: \n"))
def Word_Count():
    wordC= len(list_of_words)
    print(f"I see you want to know the exact no of words in your sentence\n {sentence} \n So the total no of words is as given below \n {wordC} word/words")
def Longest_Word():
    print(f"Okay in the sentence: \n{sentence}\nthe longest word is below:")
    print(max(list_of_words, key=len))
def Reverse_sentence():
    reversed_words= list_of_words[::-1]
    print(f"The reverse of the sentence: \n {sentence} \nis as give below:\n")
    print(' '.join(reversed_words))
def Prime_checker():
    if number <= 1:
        print(f"No way, {number} is not a prime number (-_-)")
        return
    flag= False
    for i in range(2,number):
        if(number % i == 0):
            flag= True
            break
    if flag:
        print(f"No way, {number} is not a prime number (-_-)")
    else:
        print(f"Yeah Boii, {number} is a prime number (^-^)")
def make_choice():
    print("_______________________________________________________________________________\nHey user what do you want to do now?")
    print("-" * 80)
    print("To get the word count of your sentence press 1 \nTo find the longest word press 2 \nTo reverse the sentence press 3 \nTo check if your number is a prime number press 4\nTo exit press 5")
    print("-" * 80)
    Choice= int(input("------> "))
    match Choice:
        case 1:
                Word_Count()
                make_choice()
        case 2:
                Longest_Word()
                make_choice()
        case 3:
                Reverse_sentence()
                make_choice()
        case 4:
                Prime_checker()
                make_choice()
        case 5:
                print("Goodbye User!!!")
        case _:
                print("Hey User, you made an invalid choice try again")
                make_choice()
make_choice()