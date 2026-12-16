# convert to signed 16-bit
def to_signed_16bits(value):
    value = value%65536 # keep the lowest 16 bits
    if value>=32768:
        value-=65536 # convert to a negative number
    return value

# Add two values and handle overflow
def add(ac,operand):
    result = ac + operand
    return to_signed_16bits(result)

# Subtract two values and handle overflow
def subt(ac,operand):
    result = ac - operand
    return to_signed_16bits(result)

# Reset AC to zero
def clear():
    return 0

# Multiply two values and handle overflow
def mult(ac,operand):
    result = ac * operand
    return to_signed_16bits(result)

# Divide two values and handle overflow
def div(ac,operand):
    if operand == 0: # Check for division by zero
        raise ZeroDivisionError("Division by zero")
    result = int(ac/operand) # Truncate the result toward zero
    return to_signed_16bits(result)

# Perform bitwise AND on two values
def bitwise_and(ac,operand):
    result = ac & operand
    return to_signed_16bits(result)

# Perform bitwise OR on two values
def bitwise_or(ac,operand):
    result = ac | operand
    return to_signed_16bits(result)

# Perform bitwise NOT on accumulator
def bitwise_not(ac):
    result = ~ac
    return to_signed_16bits(result)


