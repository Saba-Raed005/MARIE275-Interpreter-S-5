from memory import MemoryError
#Define the CPU class
class CPU :
    # Initialize CPU registers and execution state
    def __init__(self,memory,io):
        self.ac= 0 # Initialize accumulator
        self.pc= 0 # Initialize program counter
        self.running= True # Execution status
        self.steps= 0 # Count executed instructions
        self.memory= memory #store the memory obj 
        self.io=io # store the i/o handler 
        self.last_line = 0  # Track the last executed instruction line
     # Stop CPU execution
    def halt (self) :
        self.running= False

    # Jump to a specific memory address 
    def jump(self,address):
        self.pc=address

    # fetch the current memory cell
    def fetch (self):
        try:
            instruction = self.memory.read_cell(self.pc)

        except MemoryError as error:
            self.io.report_error(self.last_line, error.msg)

        # Check for unused memory
        if instruction is None:
            self.io.report_error(self.last_line, "Executing data")

        # Check if the current cell contains data
        if instruction["type"] != "instruction":
            line_no = instruction.get("line", self.last_line)
            self.io.report_error(line_no, "Executing data")

        # Move PC to the next instruction
        self.pc += 1

        return instruction 

    # Decode the fetched instruction
    def decode(self, instruction):
        op = instruction["op"]            # Get operation name
        operand = instruction["operand"]  # Get operand
        line_no = instruction["line"]     # Get original line number

        return op, operand, line_no
    