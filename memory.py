MEMORY_SIZE=4096
MIN_INT16= -32768
MAX_INT16=32767
MAX_HEX16=0xffff


class MemoryError(Exception):
    def __init__(self, msg, line_no=None):
        self.line_no = line_no
        self.msg = msg
        if line_no is not None:
            super().__init__(f"Error (line {line_no}): {msg}")
        else:
            super().__init__(f"Error: {msg}")


class Memory:
    def __init__(self):
        self.cells = [None] * MEMORY_SIZE
        self.symbol_table = {}

    def _check_address(self, address, line_no=None):
        if not isinstance(address, int) or address < 0 or address >= MEMORY_SIZE:
            raise MemoryError(
                f"Address out of range (0..{MEMORY_SIZE - 1}): {address}",
                line_no,
            )

    def _to_int16(self, value):
        value &= 0xFFFF
        if value >= 0x8000:
            value -= 0x10000
        return value

    def _parse_dec(self, operand, line_no):
        try:
            value = int(operand, 10)
        except ValueError:
            raise MemoryError(f"Invalid decimal value: {operand}", line_no)

        if value < MIN_INT16 or value > MAX_INT16:
            raise MemoryError(
                f"Decimal value out of 16-bit range ({MIN_INT16}..{MAX_INT16}): {operand}",
                line_no,
            )
        return value

    def _parse_hex(self, operand, line_no):
        raw = operand.strip()
        if raw.lower().startswith("0x"):
            raw = raw[2:]
        try:
            value = int(raw, 16)
        except ValueError:
            raise MemoryError(f"Invalid hexadecimal value: {operand}", line_no)

        if value < 0 or value > MAX_HEX16:
            raise MemoryError(
                f"Hexadecimal value out of 16-bit range (0000..FFFF): {operand}",
                line_no,
            )
        return self._to_int16(value)

    def _resolve_operand(self, op, operand, line_no):
        if operand is None:
            return None

        
        if op == "SKIPCOND":
            raw = operand.strip()
            if raw.lower().startswith("0x"):
                raw = raw[2:]
            try:
                val = int(raw, 16)
            except ValueError:
                raise MemoryError(f"Invalid Skipcond value: {operand}", line_no)
            if val not in (0x000, 0x400, 0x800):
                raise MemoryError(
                    f"Skipcond operand must be 000, 400, or 800 (Hex): {operand}",
                    line_no,
                )
            return val

        
        if operand in self.symbol_table:
            return self.symbol_table[operand]

        try:
            addr = int(operand, 16)
            self._check_address(addr, line_no)
            return addr
        except ValueError:
            raise MemoryError(f"Undefined symbol: {operand}", line_no)

    def load_program(self, parsed_lines):
        
        self.cells = [None] * MEMORY_SIZE
        self.symbol_table = {}

        
        address = 0
        for entry in parsed_lines:
            line_no = entry.get("line")
            label = entry.get("label")
            op = entry.get("op", "").upper()

            if op == "ORG":
                operand = entry.get("operand")
                try:
                    address = int(operand, 16)
                except (ValueError, TypeError):
                    raise MemoryError(f"Invalid ORG address: {operand}", line_no)
                self._check_address(address, line_no)
                continue

            self._check_address(address, line_no)

            if label:
                if label in self.symbol_table:
                    raise MemoryError(f"Duplicate label: {label}", line_no)
                self.symbol_table[label] = address

            address += 1

        
        address = 0
        for entry in parsed_lines:
            line_no = entry.get("line")
            op = entry.get("op", "").upper()
            operand = entry.get("operand")

            if op == "ORG":
                address = int(operand, 16)
                continue

            self._check_address(address, line_no)

            if op == "DEC":
                value = self._parse_dec(operand, line_no)
                self.cells[address] = {"type": "data", "value": value, "line": line_no}
            elif op == "HEX":
                value = self._parse_hex(operand, line_no)
                self.cells[address] = {"type": "data", "value": value, "line": line_no}
            else:
                resolved_operand = self._resolve_operand(op, operand, line_no)
                self.cells[address] = {
                    "type": "instruction",
                    "op": op,
                    "operand": resolved_operand,
                    "original_operand": operand,
                    "line": line_no,
                }

            address += 1

    def read_cell(self, address):
        
        self._check_address(address)
        return self.cells[address]

    def load(self, address):
        
        self._check_address(address)
        cell = self.cells[address]

        if cell is None:
            return 0
        if cell["type"] == "instruction":
            raise MemoryError(
                f"Cannot read instruction as data at address {address} (line {cell.get('line')})"
            )
        return cell["value"]

    def store(self, address, value):
        
        self._check_address(address)
        old_cell = self.cells[address]
        cell_data = {
            "type": "data",
            "value": self._to_int16(value),
        }
        if old_cell is not None and "line" in old_cell:
            cell_data["line"] = old_cell["line"]
        self.cells[address] = cell_data
