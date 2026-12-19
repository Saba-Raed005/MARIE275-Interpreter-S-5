#Define the CPU class
class CPU :
    # Initialize CPU registers and execution state
    def __init__(self):
        self.ac= 0 # Initialize accumulator
        self.pc= 0 # Initialize program counter
        self.running= True # Execution status
        self.steps= 0 # Count executed instructions

     # Stop CPU execution
    def halt (self) :
        self.running= False

    # Jump to a specific memory address 
    def jump(self,address):
        self.pc=address
