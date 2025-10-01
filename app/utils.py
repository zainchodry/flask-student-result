from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def generate_report(student, filename="report.pdf"):
    c = canvas.Canvas(filename, pagesize=A4)
    c.setFont("Helvetica", 14)
    c.drawString(100, 800, f"Report Card - {student.name}")
    c.drawString(100, 780, f"Roll No: {student.roll_no}")
    c.drawString(100, 760, f"Class: {student.class_name}")

    y = 720
    for mark in student.marks:
        c.drawString(100, y, f"{mark.subject.name}: {mark.score}/{mark.max_score}")
        y -= 20

    c.drawString(100, y-20, f"Total: {student.total_marks()} / {student.max_total()}")
    c.drawString(100, y-40, f"Percentage: {student.percentage():.2f}%")
    c.drawString(100, y-60, f"Grade: {student.grade()}")

    c.save()
