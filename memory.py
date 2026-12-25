MEMORY_SIZE=4096
MIN_INT16= -32768
MAX_INT16=32767
MAX_HEX16=0xffff

class MemoryError(Exception):
   def __init__(self,msg,line_no=None):
       self.line_no=line_no
       self.msg=msg
       if line_no is not None:
          super().__init__(f"Error(line {line_no}):{msg}")
      else:
          super().__init__(f"Error:{msg}")


class Memory:
    def __init__(self):
        self.cells=[None] * MEMORY_SIZE
        self.symbol_table={}
        
    def _check_address(self , address , line_no=None):
       if not isinstance(address , int) or address<0 or address>=MEMORY_SIZE:
          raise MemoryError(
             f"Address out range (0..{MEMORY_SIZE -1}): {address}",
             line_no,)

    def _to_int16(self,value):
       value &= 0xffff
       if value>=0x8000:
          value-=0x10000
       return value

    def    _parse_dec(self , operand, line_no):
       try:
          value=int(operand,10)
       except ValueError :
          raise MemoryError(f"Invalid decimal value:{operand}", line_no)
       if value<MIN_INT16 or value>MAX_INT16:
          raise MemoryError(
             f"Decimal value out of 16-bit range ({MIN_INT16}..{MAX_INT16}):{operand}",
             line_no,
             )
       return value      
       
             
