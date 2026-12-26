# MARIE275 Interpreter

A Python interpreter for **MARIE275**, an extended version of the MARIE stored-program computer architecture. It reads `.mas` assembly programs, loads instructions and data into a unified 4096-word memory, and executes them using a Fetch–Decode–Execute cycle with 16-bit two's-complement arithmetic.

---

## Project Structure

- `interpreter.py`: Main entry point and Command-Line Interface (CLI) handler.
- `parser.py`: Parses `.mas` files, strips comments/blank lines, and validates syntax and labels.
- `memory.py`: Implements the 4096-word memory, two-pass loading, symbol table construction, and data/address validation.
- `alu.py`: Performs 16-bit two's-complement arithmetic and bitwise logic operations (`Add`, `Subt`, `Mult`, `Div`, `And`, `Or`, `Not`, `Clear`).
- `cpu.py`: Implements the `AC` and `PC` registers, control flow (`Jump`, `Skipcond`, `Halt`), and the Fetch–Decode–Execute loop.
- `io_handler.py`: Manages program inputs, standard output (`Output`), trace logging (`--trace`), and standardized error reporting.
- `test_cases/`: Contains `.mas` test programs (`test1.mas` – `test15.mas`) and their corresponding expected outputs (`testN_output.txt`).

---

## How to Run the Interpreter

Make sure you have **Python 3** installed. Run the interpreter from the terminal using:

```bash
python interpreter.py <path_to_program.mas> [options]
