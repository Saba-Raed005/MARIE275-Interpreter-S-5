import argparse
from io_handler import IOHandler, IOErrorException
from parser import parse_file, ParseError
from memory import Memory, MemoryError
from cpu import CPU


def parse_arguments():
    parser = argparse.ArgumentParser(description="MARIE275 Simulator")
    parser.add_argument("filename", help="Path to the .mas file")
    parser.add_argument("--input", nargs="*", default=[], help="Input integers")
    parser.add_argument("--trace", action="store_true", help="Enable trace mode")
    return parser.parse_args()


def validate_inputs(raw_inputs, io_handler):
    valid_inputs = []
    for item in raw_inputs:
        try:
            num = int(item)
        except ValueError:
            io_handler.report_error(0, f"Invalid input '{item}': must be an integer")
        if num < -32768 or num > 32767:
            io_handler.report_error(0, f"Input {num} out of 16-bit signed range (-32768 to 32767)")
        valid_inputs.append(num)
    return valid_inputs


def main():
    args = parse_arguments()
    io_handler = IOHandler([], trace=args.trace)
    valid_inputs = validate_inputs(args.input, io_handler)
    io_handler.inputs = valid_inputs

    try:
        parsed_lines = parse_file(args.filename)

        memory = Memory()
        memory.load_program(parsed_lines)

        cpu = CPU(memory, io_handler)
        cpu.run()

    except (ParseError, MemoryError) as e:
        io_handler.report_error(e.line_no, e.msg)
    except IOErrorException as e:
        io_handler.report_error(e.line, e.message)
    except OSError as e:
        io_handler.report_error(1, f"Cannot open file: {e}")


if __name__ == "__main__":
    main()
