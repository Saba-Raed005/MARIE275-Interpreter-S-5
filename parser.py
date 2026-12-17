الرجاء عدم التعديل و اعتماد الكود لاننه لم يتم الانتهاء منه 18-12-2026 #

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

جميع التعليمات المسموحة و الاوامر المسموحة# 

ALL_OPS = NO_OPERAND | WITH_OPERAND | DATA_OPS


 صيغة ال label : #
 ببلش بحرف و يتبعه حروف و ارقام #
LABEL_RE = re.compile(r"^[A-Za-z]]*$")

خطأ في تحليل أو التحقق من سطر في ملف .mas #
class ParseError(Exception):
def__ init__(self, line_no, msg):
self.line_no = line_no
self.msg = msg
super().init(f"Error (line {line_no}): {msg}")

تجاهل التعليق بعد علامة / و المسافات الزائدة #
def parse_line(raw_line, line_no):
line = raw_line.split("/", 1)[0].strip()
 if not line:
   return None
label = None
body = line
 اذا وجد بعد الفاصلة label استخراج #
if "," in line:
 before_comma, after_comma = line.split(",", 1)
 label = before_comma.strip()
 body = after_comma.strip()

if not label or not LABEL_RE.match(label):
  raise ParseError(line_no, "Invalid label")

if not body:
  raise ParseError(line_no, "Label with no instruction")





