import sys

class IOHandler:
    def __init__(self, inputs, trace=False):
        self.inputs = inputs        # قائمة الأرقام المدخلة
        self.input_index = 0        # مؤشر الرقم الحالي
        self.trace = trace          # تفعيل التتبع أم لا

    # تعليمة Input: تعطي الرقم التالي
    def get_input(self, line_number):
        if self.input_index >= len(self.inputs):
            self.report_error(line_number, "No input left")
        value = self.inputs[self.input_index]
        self.input_index += 1
        return value

    # تعليمة Output: تطبع النتيجة
    def write_output(self, value):
        print(value)

    # طباعة التتبع (--trace)
    def print_trace(self, address, instruction, ac):
        if self.trace:
            print(f"{address:03X} {instruction} AC={ac}", file=sys.stderr)

    # طباعة الأخطاء وتوقيف البرنامج
    def report_error(self, line_number, message):
        print(f"Error (line {line_number}): {message}", file=sys.stderr)
        sys.exit(1)
