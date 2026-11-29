import shutil
import sys

src = r"c:\Users\hifzu\Downloads\T.ask\T.ask_Mini_Project_Report_Final_Submission_Clean.docx"
dst = r"c:\Users\hifzu\Downloads\T.ask\T.ask_Mini_Project_Report_Final_Submission.docx"

try:
    shutil.copyfile(src, dst)
    print("SUCCESS: Synced cleanly paginated document to T.ask_Mini_Project_Report_Final_Submission.docx")
except PermissionError:
    print("NOTICE: T.ask_Mini_Project_Report_Final_Submission.docx is currently open in Word. Please close Word and run this script to update it, or open T.ask_Mini_Project_Report_Final_Submission_Clean.docx directly.")
