# define a function get_interval()
def get_interval():

# Asks the user to input two integers a and b via the command line
    a = int(input("Please enter a: "))
    b = int(input("Please enter b: "))
#Returns a list of numbers from a to b (including a and b)
    numbers = list(range(a, b + 1))
    return numbers
print ("Hey")
