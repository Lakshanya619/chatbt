print("Hello! I am a Bias checker, what is your name?")
name = input("Enter your name: ")
print("Nice to meet you, ", name, "Ask me about any bias or differenciation feeling you are facing😇")
print("You can also aske me about tokens")
while True:
    question = input("Ask me anything: ")
    if "bias" in question.lower():
        print("Bias is a tendency to favor or disfavor something, often in an unfair way. It can be based on various factors such as race, gender, age, or personal beliefs. It's important to be aware of our biases and work towards overcoming them to create a more inclusive and fair society.")   
    elif "tokens" in question.lower():
        print("Tokens are the basic units of text that a language model processes. They can be words, subwords, or even characters. The number of tokens in a piece of text can affect how the model understands and generates responses. For example, longer texts with more tokens may require more processing time and resources.")      
    elif question.lower() in ("boys better","boys are great"):
        print("that's not true, everyone is equal regardless of gender an deveryone has different strengths and weaknesses. ")
    elif question.lower() in ("girls better","girls are great"):
        print("that's not true, everyone is equal regardless of gender an deveryone has different strengths and weaknesses. ")
    elif question.lower() in ("i am better","i am great","i am a great","you are better","you are great"):
        print("No one can be great or better than anyone else there is always pssibility that someone else or even you face downfall or you outscore someone else or someone else outscores you ")
    elif question.lower() in ("Best country","best city","best place", "best language","best programming language","best job", "best subject", "best car", "best phone", "best laptop", "best movie", "best book", "best music", "best sport", "best team", "best player"):
        print("There is no such thing as the best, it all depends on personal preferences and needs. What may be the best for one person may not be the best for another. It's important to consider various factors and make informed decisions based on individual circumstances.")
    elif question.lower() in ("i am ugly","i am not good looking","i am not beautiful","i am not handsome"):        
        print("Everyone is unique and beautiful in their own way. It's important to focus on your positive qualities and not compare yourself to others. Beauty is subjective and comes in many different forms.")
    elif question.lower() in ("i am stupid","i am not smart","i am not intelligent"):        
        print("Intelligence is not determined by a single factor and everyone has different strengths and weaknesses. It's important to focus on your abilities and continue learning and growing. Don't let negative self-talk hold you back.")
    elif question.lower() in ("i am fat","i am overweight","i am obese"):
        print("Body size does not determine a person's worth or value. It's important to focus on overall health and well-being rather than societal standards of beauty. Everyone deserves respect and kindness regardless of their body size.But its still important to aintain weight so you should workout")
    elif question.lower() in ("i am thin","i am skinny","i am underweight"):
        print("Body size does not determine a person's worth or value. You can achieve anything wih determination and hardwork.")
    elif question.lower() in ("exit","quit","bye","goodbye"):
        print("Goodbye! It was nice talking to you, ", name, "Take care and stay positive!😊")
        break
    else:
        print("I'm sorry, I don't have information on that topic. Please ask me about bias or tokens, or any other topic you are feeling discouraged about.")
        break
