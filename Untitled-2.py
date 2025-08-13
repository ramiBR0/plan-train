from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

# مسار ملف PDF الجديد
pdf_path = "/mnt/data/خطة_تضخيم_سكري_2025.pdf"
doc = SimpleDocTemplate(pdf_path, pagesize=A4)
styles = getSampleStyleSheet()
story = []

# العنوان
story.append(Paragraph("<b>خطة تدريب + جدول غذائي للتضخيم - مخصص لمرضى السكري النوع الأول</b>", styles['Title']))
story.append(Spacer(1, 12))

# بيانات الشخص
info = [
    "العمر: 16 سنة",
    "الطول: 162 سم",
    "الوزن: 55 كجم",
    "الهدف: تضخيم وبناء عضلات"
]
for i in info:
    story.append(Paragraph(i, styles['Normal']))
story.append(Spacer(1, 12))

# الاحتياجات اليومية
story.append(Paragraph("<b>📋 الاحتياجات اليومية:</b>", styles['Heading2']))
needs = [
    "السعرات الحرارية: 2100 – 2300 كالوري",
    "البروتين: 100 غ تقريبًا",
    "الكربوهيدرات: 165 – 220 غ موزعة على مدار اليوم",
    "الدهون الصحية: 60 – 70 غ"
]
for n in needs:
    story.append(Paragraph(n, styles['Normal']))
story.append(Spacer(1, 12))

# الجدول الغذائي
story.append(Paragraph("<b>🍽 الجدول الغذائي اليومي:</b>", styles['Heading2']))
meals = [
    ["الوجبة", "المكونات", "بروتين (غ)", "كربوهيدرات (غ)", "دهون (غ)"],
    ["الفطور", "60غ شوفان + كوب حليب قليل الدسم + موزة أو 3 تمرات + 2 بيضة", "20", "50", "8"],
    ["سناك قبل المدرسة/التمرين", "علبة تونة أو 80غ دجاج + شريحتين خبز أسمر + خضار", "18", "30", "4"],
    ["الغداء", "150غ دجاج/لحم/سمك + 200غ بطاطا أو 150غ أرز بني + سلطة + زيت زيتون", "35", "60", "10"],
    ["قبل التمرين", "موزة أو تفاحة + كوب زبادي يوناني", "10", "25", "3"],
    ["بعد التمرين", "100غ دجاج/سمك + 150غ بطاطا أو أرز أبيض + خضار", "25", "40", "5"],
    ["قبل النوم", "30غ مكسرات + كوب حليب قليل الدسم", "8", "10", "12"]
]

table = Table(meals, colWidths=[80, 230, 60, 60, 60])
table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.lightblue),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('GRID', (0, 0), (-1, -1), 1, colors.grey),
    ('BACKGROUND', (0, 1), (-1, -1), colors.whitesmoke),
]))
story.append(table)
story.append(Spacer(1, 20))

# الخطة التدريبية
story.append(Paragraph("<b>🏋️‍♂️ الخطة التدريبية (4 أيام في الأسبوع):</b>", styles['Heading2']))
training_plan = """
<b>اليوم 1 – صدر + ترايسبس</b><br/>
- Bench Press – 4×6-10<br/>
- Incline Dumbbell Press – 3×8-10<br/>
- Chest Fly – 3×10-12<br/>
- Triceps Pushdown – 3×10-12<br/>
- Overhead Triceps Extension – 3×10-12<br/><br/>

<b>اليوم 2 – ظهر + بايسبس</b><br/>
- Pull-ups أو Lat Pulldown – 4×6-10<br/>
- Barbell Row – 4×8-10<br/>
- Seated Cable Row – 3×10-12<br/>
- Barbell Curl – 3×8-10<br/>
- Hammer Curl – 3×10-12<br/><br/>

<b>اليوم 3 – أرجل + أكتاف</b><br/>
- Squat – 4×6-8<br/>
- Leg Press – 3×10-12<br/>
- Romanian Deadlift – 3×8-10<br/>
- Overhead Press – 4×6-10<br/>
- Lateral Raise – 3×10-12<br/><br/>

<b>اليوم 4 – Full Body</b><br/>
- Deadlift – 4×5-6<br/>
- Bench Press – 3×6-8<br/>
- Pull-ups – 3×8-10<br/>
- Lunges – 3×10-12<br/>
- Plank – 3×30-60 ثانية<br/>
"""
story.append(Paragraph(training_plan, styles['Normal']))

# ملاحظات خاصة بالسكري
story.append(Spacer(1, 12))
story.append(Paragraph("<b>⚠️ ملاحظات خاصة بمرضى السكري النوع الأول:</b>", styles['Heading2']))
diabetes_notes = [
    "قياس السكر قبل وأثناء وبعد التمرين.",
    "إذا كان السكر أقل من 100، تناول كربوهيدرات سريعة (تمر أو عصير).",
    "إذا كان السكر أعلى من 250 مع كيتونات، تجنب التمرين.",
    "احرص على توزيع الكربوهيدرات على مدار اليوم."
]
for note in diabetes_notes:
    story.append(Paragraph("- " + note, styles['Normal']))

# إنشاء ملف PDF
doc.build(story)
pdf_path
