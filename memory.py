MEMORY_SIZE=4096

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
        
