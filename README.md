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
```

### Command-Line Options

| Option | Description | Example |
| :--- | :--- | :--- |
| `<program.mas>` | **(Required)** Path to the MARIE275 assembly file to execute. | `python interpreter.py test_cases/test1.mas` |
| `--input <vals...>` | Space-separated 16-bit signed integers (`-32768` to `32767`) passed in order to `Input` instructions. | `python interpreter.py test_cases/test5.mas --input 6 7` |
| `--trace` | Prints execution trace (`address`, `instruction`, and `AC` value) to `stderr` after every step, including `Halt`. | `python interpreter.py test_cases/test1.mas --trace` |

### Usage Examples

1. **Basic execution:**
   ```bash
   python interpreter.py test_cases/test1.mas
   ```

2. **Execution with input values:**
   ```bash
   python interpreter.py test_cases/test5.mas --input 10 20
   ```

3. **Execution with trace mode enabled:**
   ```bash
   python interpreter.py test_cases/test1.mas --trace
   ```

---

## How to Run the Test Cases

Each test case in `test_cases/` consists of:
- `testN.mas`: The assembly program (the first line comment specifies the required `--input` values, e.g., `/ Input: 6 7` or `/ Input: none`).
- `testN_output.txt`: The expected output printed by the interpreter.

### Running a Single Test Case
Check the first line of `testN.mas` for the required inputs, then run:

```bash
# Example for a test with no inputs
python interpreter.py test_cases/test1.mas

# Example for a test with inputs
python interpreter.py test_cases/test15.mas --input 10
```

### Comparing Output Automatically (Linux / macOS / Git Bash)
```bash
python interpreter.py test_cases/test1.mas > actual_output.txt
diff -u test_cases/test1_output.txt actual_output.txt
```
*(If `diff` produces no output, the test passed completely).*

### Comparing Output Automatically (Windows PowerShell)
```powershell
python interpreter.py test_cases/test1.mas | Out-File -Encoding utf8 actual_output.txt
Compare-Object (Get-Content test_cases/test1_output.txt) (Get-Content actual_output.txt)
```
