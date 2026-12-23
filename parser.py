import re 
تعليمات بدون معاملل #
NO_OPERAND = {"CLEAR", "NOT", "INPUT", "OUTPUT", "HALT"}

تعليمات تحتاج معامل واحد فقط # 
WITH_OPERAND = {
"LOAD",
"STORE",
"ADD",
"SUBT",
"MULT",
"DIV",
"AND",
"OR",
"JUMP",
"SKIPCOND",
}

اوامر البيانات #
DATA_OPS = {"DEC", "HEX"}

جميع التعليمات المسموحة و الاوامر المسموحة # 

ALL_OPS = NO_OPERAND | WITH_OPERAND | DATA_OPS

  يبدأ بحرف و يتبعه حروف او ارقام فقط : label  صيغة  ال #
# صيغة ال label يبدأ بحرف و يتبعه حروف اوارقام 

LABEL_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_]*$")

DEC_RE = re.compile(r"^[+-]?[0-9]+$")
HEX_RE = re.compile(r"^[0-9A-Fa-f]+$")


  .mas خطأ في تحليل أو التحقق من سطر في ملف #
class ParseError(Exception):
  def __init__(self, line_no, msg):
    self.line_no = line_no
    self.msg = msg
    super().__init__(f"Error (line {line_no}): {msg}")

تجاهل التعليق بعد علامة / و المسافات الزائدة #
def parse_line(raw_line, line_no):
  line = raw_line.split("/", 1)[0].strip()
  تجاهل الاسطلر الفارغة #
  if not line:
    return None
  label = None
  body = line
 اذا وجد بعد الفاصلة label استخراج #
  if "," in line:
   before_comma, after_comma = line.split(",", 1)
   label = before_comma.strip()
   body = after_comma.strip()

   if not label or not LABEL_RE.fullmatch(label):
     raise ParseError(line_no, "Invalid label")

   if not body:
     raise ParseError(line_no, "Label with no instruction")

قسيم باقي السطر إلى تعليمة ومعاملاتت #
  parts = body.split()
  op = parts[0].upper()
  args = parts[1:]

التحقق من أن التعليمة معروفة #
  if op not in ALL_OPS:
    raise ParseError(line_no, "Unknown instruction")

تعليمات لا تأخذ معامل #
  if op in NO_OPERAND:
   if args:
     raise ParseError(line_no, "Extra operand")
   return {"line": line_no, "label": label, "op": op, "operand": None}
 
أي تعليمة أو أمر بيانات هنا يحتاج معاملاً واحداً فقط #
  if len(args) != 1:
   raise ParseError(line_no, "Missing or extra operand")
  operand = args[0]


  Skipcond التحقق من شرط #
  if op == "SKIPCOND":
    if operand not in {"000", "400", "800"}:
      raise ParseError(line_no, "Invalid Skipcond condition")
( من -32768 الى 32767  ) DEC التحقق من مدى القيمة العشرية #
  elif op == "DEC":
   if not DEC_RE.fullmatch(operand):
     raise ParseError(line_no,"Invalid decimal number")
   try:
     num = int(operand, 10)
   except ValueError:
     raise ParseError(line_no, "Invalid decimal number")
   if num < -32768 or num > 32767:
    raise ParseError(line_no, "Number out of range")
     
      (  FFFF من 0000 الى  )HEX التحقق من مدى القيمة السداسية عشرية #
  elif op=="HEX":
     if not HEX_RE.fullmatch(operand):
        raise ParseError(line_no,"Invalid hexadecimal number" )
     num = int(operand,16)
     if num < 0x0000 or num > 0xFFFF:
        raise ParseError(line_no, "Number out of range")
  else:
     if not LABEL_RE.fullmatch(operand):
       if not HEX_RE.fullmatch(operand):
         raise ParseError(line_no,"Invalid operand")
       address = int(operand,16)
       if address  > 0xFFF:
         raise ParseError(line_no , "Address out of range")
  return {"line": line_no, "label": label, "op": op, "operand": operand}     
  

def parse_file(file_path):
    قراءة الملف سطر بسطر مع حفظ رقم السطر الحقيقي # 
  with open(file_path, "r", encoding="utf-8") as f:
    raw_lines = f.readlines()
  parsed_lines = []
  for line_no, raw_line in enumerate(raw_lines, start=1):
    item = parse_line(raw_line, line_no)
    if item is not None:
      parsed_lines.append(item)
  return parsed_lines

