import re

def calculate(command):

    command = command.lower()

    command = command.replace("what is", "")
    command = command.replace("calculate", "")
    command = command.replace("plus", "+")
    command = command.replace("add", "+")
    command = command.replace("minus", "-")
    command = command.replace("subtract", "-")
    command = command.replace("times", "*")
    command = command.replace("multiply", "*")
    command = command.replace("into", "*")
    command = command.replace("divide", "/")
    command = command.replace("by", "/")
    command = command.replace("divide by", "/")

    try:
        expression = re.findall(r'[0-9+\-*/.]+', command)
        expression = "".join(expression)

        result = eval(expression)

        return result

    except:
        return "Calculation error"