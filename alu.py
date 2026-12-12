def to_signed_16bits(value):
    value = value%65536
    if value>=32768:
        value-=65536
    return value