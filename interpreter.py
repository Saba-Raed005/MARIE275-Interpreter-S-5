import argparse
from io_handler import IOHandler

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
    io = IOHandler([], trace=args.trace)
    io.inputs = validate_inputs(args.input, io)
    
    print("File to run:", args.filename)
    print("Validated inputs:", io.inputs)
    print("Trace mode:", args.trace)

if __name__ == "__main__":
    main()
