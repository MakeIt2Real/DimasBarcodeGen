import turtle
def text_to_binary(input_string):
    return ' '.join(format(ord(char), '08b') for char in input_string)
def binary_to_text(binary_string):
    # Split by spaces, or if no spaces, split every 8 bits
    if ' ' in binary_string:
        binary_values = binary_string.split()
    else:
        binary_values = [binary_string[i:i + 8] for i in range(0, len(binary_string), 8)]
    return ''.join(chr(int(b, 2)) for b in binary_values)
print("This code will turn you text into a barcode!")
data = input("What word do you want to input: ")

binary_output = text_to_binary(data)
print(binary_output)
x = 0
coords = -300
t = turtle.Turtle()
t.pensize(2)
character_count = len(binary_output)
for i in range(character_count):

    if binary_output[x] == '1':
        t.pensize(2)
        t.penup()
        t.goto(coords,30)
        t.pendown()
        t.setheading(90)
        t.forward(20)
    else:
        t.penup()
        t.goto(coords + 3, 30)
    coords = coords + 3

    x = x + 1
t.setheading(180)
t.penup()
t.goto(300,30)
turtle.done()
