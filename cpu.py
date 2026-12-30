from memory import MemoryError
import alu 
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

        # Skip the next instruction if the condition is true
    def skipcond(self, condition, line_no):

        # Check if AC is negative
        if condition in ("000", 0):
            if self.ac < 0:
                self.pc += 1

        # Check if AC is zero
        elif condition in ("400", 400, 0x400):
            if self.ac == 0:
                self.pc += 1

        # Check if AC is positive
        elif condition in ("800", 800, 0x800):
            if self.ac > 0:
                self.pc += 1

        else:
            self.io.report_error(line_no, "Invalid Skipcond condition")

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

        # Execute the decoded instruction
    def execute(self, op, operand, line_no):

        # Stop CPU execution
        if op == "HALT":
            self.halt()

        # Jump to the specified address
        elif op == "JUMP":
            self.jump(operand)

        # Load a value from memory into AC
        elif op == "LOAD":
            self.ac = self.memory.load(operand)

        # Load a value using indirect addressing
        elif op == "LOADI":
            address = self.memory.load(operand)
            self.ac = self.memory.load(address)    

        # Store AC value in memory
        elif op == "STORE":
            self.memory.store(operand, self.ac)

        # Store AC using indirect addressing
        elif op == "STOREI":
            address = self.memory.load(operand)
            self.memory.store(address, self.ac)

        # Reset AC to zero
        elif op == "CLEAR":
            self.ac = alu.clear()

        # Add a memory value to AC
        elif op == "ADD":
            self.ac = alu.add(self.ac, self.memory.load(operand))

        # Add a value using indirect addressing
        elif op == "ADDI":
            address = self.memory.load(operand)
            self.ac = alu.add(self.ac, self.memory.load(address))    

        # Subtract a memory value from AC
        elif op == "SUBT":
            self.ac = alu.subt(self.ac, self.memory.load(operand))

        # Multiply AC by a memory value
        elif op == "MULT":
            self.ac = alu.mult(self.ac, self.memory.load(operand))

        # Divide AC by a memory value
        elif op == "DIV":
            self.ac = alu.div(self.ac, self.memory.load(operand))

        # Perform bitwise AND
        elif op == "AND":
            self.ac = alu.bitwise_and(self.ac, self.memory.load(operand))

        # Perform bitwise OR
        elif op == "OR":
            self.ac = alu.bitwise_or(self.ac, self.memory.load(operand))

        # Perform bitwise NOT
        elif op == "NOT":
            self.ac = alu.bitwise_not(self.ac)    
                # Read the next input value into AC
        elif op == "INPUT":
            self.ac = self.io.get_input(line_no)

        # Print the current AC value
        elif op == "OUTPUT":
            self.io.write_output(self.ac)
                # Perform conditional skipping
        elif op == "SKIPCOND":
            self.skipcond(operand, line_no)    
        # Execute one instruction
    def step(self):
        address = self.pc  # Save the current instruction address
        # Fetch and decode the instruction
        instruction = self.fetch()
        op, operand, line_no = self.decode(instruction)
                # Check the maximum execution limit
        if self.steps >= 100000:
            self.io.report_error(line_no, "Too many steps")
        # Execute the instruction and handle errors
        try:
            self.execute(op, operand, line_no)

        except ZeroDivisionError:
            self.io.report_error(line_no, "Division by zero")

        except MemoryError as error:
            self.io.report_error(line_no, error.msg)

        # Update execution information
        self.steps += 1
        self.last_line = line_no 
        # Format the instruction for tracing
        instruction_text = op.title()
        original_operand = instruction.get("original_operand")

        if original_operand is not None:
            instruction_text += f" {original_operand}"  

        # Print the execution trace
        self.io.print_trace(address, instruction_text, self.ac)
        # Run the program until Halt or an error occurs
    def run(self):
        while self.running:
            self.step()
            