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

