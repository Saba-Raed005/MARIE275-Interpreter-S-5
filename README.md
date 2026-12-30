# MARIE275 Interpreter

A Python-based interpreter for the MARIE (Machine Architecture that is Really Intuitive and Easy) assembly language. It parses, executes, and traces `.mas` programs while handling 16-bit arithmetic, logic operations, branching, and I/O.

## Project Structure


- `interpreter.py` — Main entry point to run `.mas` programs.
- `io_handler.py` — Handles program input, output formatting, and execution tracing.
- `cpu.py` — Implements the MARIE CPU instructions and execution logic.
- `alu.py` — Handles 16-bit arithmetic and logic operations.
- `memory.py` — Manages the simulated memory and label/address mapping.
- `parser.py` — Parses `.mas` assembly files into instructions and data.
- `test_cases/` — Contains test `.mas` programs and their expected `*_output.txt` files.
## Requirements

- Python 3.8 or higher

## Running the Interpreter

### Basic Usage (No Input)
Run a MARIE program that does not require any input:
```bash
python interpreter.py test_cases/test5.mas
```

### Using `--input`
For programs that use the `Input` instruction, pass space-separated integer values using `--input`:
```bash
python interpreter.py test_cases/test10.mas --input -12
```
Example with multiple inputs:
```bash
python interpreter.py test_cases/test1.mas --input 6 7
```

### Using `--trace`
To inspect step-by-step execution details (PC, instruction, AC, etc.), add the `--trace` flag:
```bash
python interpreter.py test_cases/test10.mas --input -12 --trace
```

## Running Test Cases

To run a test case and save its output (including error messages) to a file:
```bash
python interpreter.py test_cases/test10.mas --input -12 > actual_output.txt 2>&1
```

## Comparing Outputs

Compare the actual output with the expected output file in `test_cases/`:

**On Windows (CMD):**
```bash
fc test_cases\test10_output.txt actual_output.txt
```

**On Linux / macOS:**
```bash
diff test_cases/test10_output.txt actual_output.txt
```

## Example Test Cases

- **Test 5 (`test5.mas`)** — No input. Verifies division by zero runtime error handling.
  ```bash
  python interpreter.py test_cases/test5.mas
  ```
- **Test 10 (`test10.mas`)** — Input: `-12`. Computes the absolute value of a negative input.
  ```bash
  python interpreter.py test_cases/test10.mas --input -12
  ```

## Bonus: Indirect Addressing Instructions

The interpreter also supports three additional instructions:

- `LoadI X` — Loads a value into AC using the address stored at X.
- `StoreI X` — Stores AC at the address stored at X.
- `AddI X` — Adds the value at the address stored at X to AC.

### Bonus Test Cases

- **Test 16** — Tests LoadI and AddI. Expected outputs: 12 and 24.

```bash
python interpreter.py test_cases/test16.mas
```

- **Test 17** — Tests StoreI and LoadI. Expected output: 20.

```bash
python interpreter.py test_cases/test17.mas
```