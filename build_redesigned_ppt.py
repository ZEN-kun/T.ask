import os
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

OUTPUT_PATH = r'c:\Users\hifzu\Downloads\T.ask\T.ask_Methodist_College_Redesigned_Presentation.pptx'

# Colors matching Methodist College Ochre + Modern Corporate Palette
OCHRE = RGBColor(204, 102, 0)         # #CC6600 Official Methodist Ochre
DARK_NAVY = RGBColor(15, 23, 42)      # #0F172A Slate 900
TEXT_MAIN = RGBColor(30, 41, 59)      # #1E293B Slate 800
TEXT_MUTED = RGBColor(100, 116, 139)  # #64748B Slate 500
CARD_BG = RGBColor(248, 250, 252)     # #F8FAFC Slate 50
CARD_BORDER = RGBColor(226, 232, 240) # #E2E8F0 Border
WHITE = RGBColor(255, 255, 255)
ACCENT_BLUE = RGBColor(29, 78, 216)   # Blue
ACCENT_GREEN = RGBColor(21, 128, 61)  # Green
ACCENT_RED = RGBColor(185, 28, 28)    # Red

SHIELD_LOGO = os.path.abspath('methodist_logo.png')
BANNER_LOGO = os.path.abspath('extracted_ref_images/slide_1_img_4_Picture 2.png')

def build_presentation():
    prs = Presentation()
    # Standard 4:3 template (10.0 x 7.5 inches) matching college format
    prs.slide_width = Inches(10.0)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    def add_base_slide(title_text):
        slide = prs.slides.add_slide(blank_layout)

        # White background
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10.0), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = WHITE
        bg.line.fill.background()

        # Ochre Title Banner (aligned with plenty of breathing room)
        banner = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(0.4), Inches(7.6), Inches(0.95))
        banner.fill.solid()
        banner.fill.fore_color.rgb = OCHRE
        banner.line.fill.background()

        tf = banner.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.25)
        tf.margin_top = Inches(0.18)
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.name = 'Arial'
        p.font.size = Pt(23)
        p.font.bold = True
        p.font.color.rgb = WHITE

        # Methodist College Shield Logo on top right (never overlapping banner)
        if os.path.exists(SHIELD_LOGO):
            slide.shapes.add_picture(SHIELD_LOGO, Inches(8.5), Inches(0.32), width=Inches(1.05))

        # Bottom footer bar
        footer = slide.shapes.add_textbox(Inches(0.6), Inches(7.1), Inches(8.8), Inches(0.35))
        ftf = footer.text_frame
        ftf.margin_top = ftf.margin_bottom = ftf.margin_left = ftf.margin_right = 0
        fp = ftf.paragraphs[0]
        fp.text = "T.ask: Automated Task Assigner and Manager | Dept. of CSE, Methodist College of Engg. & Tech."
        fp.font.name = 'Calibri'
        fp.font.size = Pt(9.5)
        fp.font.color.rgb = TEXT_MUTED

        return slide

    def add_content_card(slide, points, subheader=None):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.5), Inches(8.8), Inches(5.4))
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = CARD_BORDER
        card.line.width = Pt(1.2)

        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.35)
        tf.margin_right = Inches(0.35)
        tf.margin_top = Inches(0.3)
        tf.margin_bottom = Inches(0.25)

        start_idx = 0
        if subheader:
            p_sub = tf.paragraphs[0]
            p_sub.text = subheader
            p_sub.font.name = 'Arial'
            p_sub.font.size = Pt(16)
            p_sub.font.bold = True
            p_sub.font.color.rgb = OCHRE
            p_sub.space_after = Pt(12)
            start_idx = 1

        for idx, (headline, detail) in enumerate(points):
            p = tf.paragraphs[0] if (idx == 0 and not subheader) else tf.add_paragraph()
            p.font.name = 'Calibri'
            p.line_spacing = 1.15
            p.space_after = Pt(10)

            # Bullet icon / headline
            r_bullet = p.add_run()
            r_bullet.text = "•  "
            r_bullet.font.size = Pt(14)
            r_bullet.font.bold = True
            r_bullet.font.color.rgb = OCHRE

            r_head = p.add_run()
            r_head.text = headline + ": "
            r_head.font.size = Pt(14.5)
            r_head.font.bold = True
            r_head.font.color.rgb = DARK_NAVY

            r_det = p.add_run()
            r_det.text = detail
            r_det.font.size = Pt(13.5)
            r_det.font.bold = False
            r_det.font.color.rgb = TEXT_MAIN

    def add_diagram_slide(title_text, image_path):
        slide = add_base_slide(title_text)
        if os.path.exists(image_path):
            slide.shapes.add_picture(image_path, Inches(0.6), Inches(1.45), width=Inches(8.8), height=Inches(5.5))
        return slide

    # =========================================================================
    # SLIDE 1: TITLE SLIDE
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10.0), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = WHITE
    bg1.line.fill.background()

    # Top College Banner
    if os.path.exists(BANNER_LOGO):
        s1.shapes.add_picture(BANNER_LOGO, Inches(1.5), Inches(0.2), width=Inches(7.0))

    # Department Banner
    dept_box = s1.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9.0), Inches(0.5))
    dtf = dept_box.text_frame
    dp = dtf.paragraphs[0]
    dp.text = "DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING"
    dp.font.name = 'Arial'
    dp.font.size = Pt(13)
    dp.font.bold = True
    dp.font.color.rgb = DARK_NAVY
    dp.alignment = PP_ALIGN.CENTER

    # Project Title Card (Eye-catching)
    proj_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(2.1), Inches(8.4), Inches(1.7))
    proj_card.fill.solid()
    proj_card.fill.fore_color.rgb = CARD_BG
    proj_card.line.color.rgb = OCHRE
    proj_card.line.width = Pt(1.8)

    ptf = proj_card.text_frame
    ptf.margin_top = Inches(0.2)
    pp1 = ptf.paragraphs[0]
    pp1.text = "T.ask: Automated Task Assigner and Manager"
    pp1.font.name = 'Georgia'
    pp1.font.size = Pt(24)
    pp1.font.bold = True
    pp1.font.color.rgb = OCHRE
    pp1.alignment = PP_ALIGN.CENTER

    pp2 = ptf.add_paragraph()
    pp2.text = "\"What are your task?\""
    pp2.font.name = 'Calibri'
    pp2.font.size = Pt(16)
    pp2.font.italic = True
    pp2.font.bold = True
    pp2.font.color.rgb = DARK_NAVY
    pp2.alignment = PP_ALIGN.CENTER

    pp3 = ptf.add_paragraph()
    pp3.text = "A Mini-Project Review Presentation  |  BATCH NO : MP24CSEC17"
    pp3.font.name = 'Calibri'
    pp3.font.size = Pt(12)
    pp3.font.bold = True
    pp3.font.color.rgb = TEXT_MUTED
    pp3.alignment = PP_ALIGN.CENTER

    # Student Team Table
    s_table_shape = s1.shapes.add_table(4, 3, Inches(0.8), Inches(4.05), Inches(8.4), Inches(1.4))
    s_table = s_table_shape.table
    s_table.columns[0].width = Inches(1.2)
    s_table.columns[1].width = Inches(4.2)
    s_table.columns[2].width = Inches(3.0)

    team_data = [
        ("S.NO.", "STUDENT NAME", "ROLL NO."),
        ("1.", "Mohammed Hifzan", "160722733001"),
        ("2.", "Syed Abdul Rahman", "160722733002"),
        ("3.", "Mohammed Zeeshan", "160722733003")
    ]
    for r_idx, row in enumerate(team_data):
        for c_idx, val in enumerate(row):
            cell = s_table.cell(r_idx, c_idx)
            cell.text = val
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            p.font.name = 'Calibri'
            p.font.size = Pt(12)
            if r_idx == 0:
                p.font.bold = True
                p.font.color.rgb = WHITE
                cell.fill.solid()
                cell.fill.fore_color.rgb = OCHRE
            else:
                p.font.color.rgb = DARK_NAVY
                if c_idx == 1:
                    p.font.bold = True
                cell.fill.solid()
                cell.fill.fore_color.rgb = WHITE

    # Supervisor & Coordinator details
    guide_box = s1.shapes.add_textbox(Inches(0.8), Inches(5.65), Inches(4.0), Inches(1.4))
    gtf = guide_box.text_frame
    gp1 = gtf.paragraphs[0]
    gp1.text = "Under the Guidance of:"
    gp1.font.name = 'Arial'
    gp1.font.size = Pt(12)
    gp1.font.bold = True
    gp1.font.color.rgb = DARK_NAVY

    gp2 = gtf.add_paragraph()
    gp2.text = "Mrs. Keerthi\nAssociate Professor, CSE Dept"
    gp2.font.name = 'Calibri'
    gp2.font.size = Pt(12)
    gp2.font.color.rgb = TEXT_MAIN

    coord_box = s1.shapes.add_textbox(Inches(5.2), Inches(5.65), Inches(4.0), Inches(1.4))
    ctf = coord_box.text_frame
    cp1 = ctf.paragraphs[0]
    cp1.text = "Project Coordinator:"
    cp1.font.name = 'Arial'
    cp1.font.size = Pt(12)
    cp1.font.bold = True
    cp1.font.color.rgb = DARK_NAVY

    cp2 = ctf.add_paragraph()
    cp2.text = "Mrs. Deepthi Joshi\nAssistant Professor, CSE Dept"
    cp2.font.name = 'Calibri'
    cp2.font.size = Pt(12)
    cp2.font.color.rgb = TEXT_MAIN

    # =========================================================================
    # SLIDE 2: TABLE OF CONTENTS (Clean 2-Column High Readability Layout)
    # =========================================================================
    s2 = add_base_slide("Table of Contents")
    toc_card = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.5), Inches(8.8), Inches(5.4))
    toc_card.fill.solid()
    toc_card.fill.fore_color.rgb = CARD_BG
    toc_card.line.color.rgb = CARD_BORDER

    # Column 1
    t1_box = s2.shapes.add_textbox(Inches(0.9), Inches(1.7), Inches(4.0), Inches(5.0))
    t1 = t1_box.text_frame
    t1.word_wrap = True
    col1 = [
        "1. Abstract",
        "2. Introduction",
        "3. Problem Statement",
        "4. Project Objectives",
        "5. Scope of Project",
        "6. Literature Survey",
        "7. Related Work Comparison",
        "8. Technologies Used"
    ]
    for i, item in enumerate(col1):
        p = t1.paragraphs[0] if i == 0 else t1.add_paragraph()
        p.text = item
        p.font.name = 'Calibri'
        p.font.size = Pt(15.5)
        p.font.bold = True
        p.font.color.rgb = DARK_NAVY
        p.space_after = Pt(14)

    # Column 2
    t2_box = s2.shapes.add_textbox(Inches(5.1), Inches(1.7), Inches(4.1), Inches(5.0))
    t2 = t2_box.text_frame
    t2.word_wrap = True
    col2 = [
        "9. Proposed Methodology & Pipeline",
        "10. Advantages & Limitations",
        "11. 5-Tier System Architecture",
        "12. UML Diagrams (Use Case, Sequence, Class, Activity)",
        "13. Procedure & Algorithms",
        "14. Implementation & Results",
        "15. Project Timeline",
        "16. Conclusion & PO/PSO Mapping"
    ]
    for i, item in enumerate(col2):
        p = t2.paragraphs[0] if i == 0 else t2.add_paragraph()
        p.text = item
        p.font.name = 'Calibri'
        p.font.size = Pt(15.5)
        p.font.bold = True
        p.font.color.rgb = DARK_NAVY
        p.space_after = Pt(14)

    # =========================================================================
    # SLIDE 3: ABSTRACT
    # =========================================================================
    s3 = add_base_slide("Abstract")
    add_content_card(s3, [
        ("The Industry Dilemma", "Meetings are central to enterprise decision-making, yet up to 67% of action items are forgotten or delayed due to manual minute drafting and fragmented follow-ups."),
        ("Autonomous Ingestion", "T.ask ingests multi-format audio (.mp4, .mp3, .wav, .m4a) and notes via a Flutter mobile client, converting spoken discussions into trackable deliverables with zero manual typing."),
        ("AI Speech Intelligence", "Employs AssemblyAI for high-accuracy speech-to-text with automated speaker diarization, distinguishing speaker turns and ownership."),
        ("Semantic Extraction", "Google Gemini 1.5 Pro analyzes transcript context, extracting tasks, assignees, deadlines, and urgency ratings strictly validated by Pydantic V2 schemas into Cloud Firestore."),
        ("Two-Way Closure Loop", "Dispatches tasks directly to assignees via Meta WhatsApp Business API. Team members complete items simply by replying 'DONE <ID>', closing the loop with sub-1.2s latency.")
    ], subheader="Transforming Spoken Discussions into Verified Deliverables")

    # =========================================================================
    # SLIDE 4: INTRODUCTION
    # =========================================================================
    s4 = add_base_slide("Introduction")
    add_content_card(s4, [
        ("Post-Meeting Execution Gap", "Substantial engineering hours are spent in discussions, yet execution breaks down immediately post-call as verbal commitments dissipate."),
        ("Autonomous Pipeline", "T.ask builds a unified bridge from raw spoken audio to structured, assigned tickets on mobile devices and messaging channels."),
        ("Multi-Modal Accessibility", "Supports audio recordings, voice notes, live transcripts, and document uploads (.txt, .docx) up to 100MB."),
        ("Zero-Friction Adoption", "Eliminates enterprise 'tool fatigue' by delivering actionable alerts to WhatsApp, where employees are already active throughout the day."),
        ("Real-Time Accountability", "Equips team managers with live Firestore dashboards tracking Total, Pending, Completed, and Overdue deliverables.")
    ], subheader="Automating Accountability in Enterprise & Student Workflows")

    # =========================================================================
    # SLIDE 5: PROBLEM STATEMENT
    # =========================================================================
    s5 = add_base_slide("Problem Statement")
    add_content_card(s5, [
        ("Information Entropy", "Crucial deliverables negotiated during fast-paced meetings remain trapped in unindexed audio recordings or messy handwritten notes."),
        ("Manual Delegation Bottleneck", "Team managers spend excessive administrative hours manually listening, typing meeting minutes, and filing tickets."),
        ("Tool Fatigue & Low Adoption", "Employees frequently neglect checking complex standalone project apps (Jira/Trello), missing deadlines and blocking team milestones."),
        ("Lack of Real-Time Visibility", "Managers have no automated mechanism to verify whether assignees acknowledged tasks until subsequent sync meetings."),
        ("The Core Need", "An automated, intelligent platform that transcribes meetings, extracts structured tasks, and verifies completion through ubiquitous messaging.")
    ], subheader="Overcoming Friction in Post-Meeting Coordination")

    # =========================================================================
    # SLIDE 6: OBJECTIVE
    # =========================================================================
    s6 = add_base_slide("Project Objectives")
    add_content_card(s6, [
        ("Autonomous Processing", "Eliminate manual meeting minute drafting through automatic audio ingestion and transcription."),
        ("Acoustic Speaker Diarization", "Integrate AssemblyAI to distinguish speaker turns and accurately attribute action items to team members."),
        ("High-Precision AI Extraction", "Leverage Google Gemini 1.5 Pro to extract summaries, key decisions, assignees, deadlines, and priorities."),
        ("Frictionless WhatsApp Dispatch", "Route outbound alerts to assignees' phones with actionable tokens via Meta WhatsApp Business Cloud API."),
        ("Bi-Directional Closure", "Allow assignees to mark tasks completed by replying 'DONE <ID>' via WhatsApp, triggering immediate cloud sync."),
        ("Real-Time Executive Dashboard", "Deliver a responsive Flutter mobile app with dark-mode UI, live statistics, and proactive overdue escalations.")
    ], subheader="Core Engineering Goals of the T.ask Platform")

    # =========================================================================
    # SLIDE 7: SCOPE OF PROJECT
    # =========================================================================
    s7 = add_base_slide("Scope of Project")
    add_content_card(s7, [
        ("Multi-Format Media Support", "Ingestion and acoustic analysis of .mp4, .mp3, .wav, .m4a files and text notes up to 100MB."),
        ("Intelligent Context Parsing", "Advanced prompt engineering for zero-shot task extraction, date normalization, and Pydantic schema validation."),
        ("Cross-Platform Mobile App", "Flutter 3.x client supporting Android & iOS with Clean MVVM Riverpod architecture and offline caching."),
        ("Meta Cloud API Integration", "Two-way WhatsApp webhook gateway for outbound notifications and inbound command resolution."),
        ("Real-Time Cloud Persistence", "Google Cloud Firestore synchronization across mobile clients and asynchronous FastAPI microservices."),
        ("Target End-Users", "Agile software sprint teams, academic project groups, corporate committees, and SME task forces.")
    ], subheader="Functional Boundaries & Deliverables")

    # =========================================================================
    # SLIDE 8: LITERATURE SURVEY
    # =========================================================================
    s8 = add_base_slide("Literature Survey")
    add_content_card(s8, [
        ("Automatic Speech Recognition (ASR)", "Evaluated neural acoustic architectures (Wav2Vec2, Conformer, Whisper) for noise resilience and multi-speaker transcription."),
        ("Neural Speaker Diarization", "Analyzed x-vector clustering and End-to-End Neural Diarization (EEND) to solve overlapping speech and speaker attribution."),
        ("LLM Contextual Task Extraction", "Reviewed 2023-2025 research demonstrating LLMs' superior zero-shot context reasoning compared to traditional rule-based NLP."),
        ("Conversational UI (CUI) Adoption", "HCI studies show 3.4x higher response rates when task notifications occur via native messaging apps (WhatsApp) vs. dedicated web dashboards."),
        ("Reactive Mobile State Architecture", "Benchmarked Riverpod StateNotifierProvider for high-frequency cloud sync and fail-safe offline operation.")
    ], subheader="Academic Foundations & Technical Insights")

    # =========================================================================
    # SLIDE 9: RELATED WORK COMPARISON (Unified Clean Table with Large Font)
    # =========================================================================
    s9 = add_base_slide("Related Work Comparison")
    rw_card = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.5), Inches(8.8), Inches(5.4))
    rw_card.fill.solid()
    rw_card.fill.fore_color.rgb = CARD_BG
    rw_card.line.color.rgb = CARD_BORDER

    rw_table_shape = s9.shapes.add_table(5, 5, Inches(0.8), Inches(1.8), Inches(8.4), Inches(4.8))
    rw_table = rw_table_shape.table
    rw_table.columns[0].width = Inches(1.8)
    rw_table.columns[1].width = Inches(1.6)
    rw_table.columns[2].width = Inches(1.6)
    rw_table.columns[3].width = Inches(1.6)
    rw_table.columns[4].width = Inches(1.8)

    rw_data = [
        ("Platform", "Input Modality", "Speaker Diarize", "AI Extraction", "2-Way Closure"),
        ("Otter.ai", "Live / Audio", "Basic", "Key Bullets", "No (Web Portal)"),
        ("Fireflies.ai", "Meeting Bot", "Cloud ASR", "Keyword-based", "No (Web Portal)"),
        ("Jira / Trello", "Manual Entry", "N/A", "Manual Tickets", "No (Portal Login)"),
        ("T.ask (Proposed)", "Audio & Docs", "AssemblyAI", "Gemini 1.5 Pro", "Yes (WhatsApp 'DONE')")
    ]
    for r_idx, row in enumerate(rw_data):
        for c_idx, val in enumerate(row):
            cell = rw_table.cell(r_idx, c_idx)
            cell.text = val
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            p.font.name = 'Calibri'
            p.font.size = Pt(13)
            if r_idx == 0:
                p.font.bold = True
                p.font.color.rgb = WHITE
                cell.fill.solid()
                cell.fill.fore_color.rgb = OCHRE
            elif r_idx == 4:
                p.font.bold = True
                p.font.color.rgb = DARK_NAVY
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor(254, 243, 199) # Gold tint
            else:
                p.font.color.rgb = TEXT_MAIN
                cell.fill.solid()
                cell.fill.fore_color.rgb = WHITE

    # =========================================================================
    # SLIDE 10: TECHNOLOGY
    # =========================================================================
    s10 = add_base_slide("Technologies Used")
    add_content_card(s10, [
        ("Mobile Frontend", "Flutter 3.x, Dart, Riverpod 2.x State Management, Material 3 Dark Theme."),
        ("Backend Framework", "Python 3.11+, FastAPI (high-concurrency RESTful API), Uvicorn ASGI Server."),
        ("Speech Intelligence", "AssemblyAI API (Speech-to-Text with automated Speaker Diarization)."),
        ("Generative AI Engine", "Google Gemini 1.5 Pro via Google AI Studio API for contextual action extraction."),
        ("Database & Persistence", "Google Cloud Firestore (real-time cloud sync) + SQLite / PostgreSQL."),
        ("Messaging Gateway", "Meta WhatsApp Business Cloud API & Webhooks for bi-directional status closure."),
        ("Build & Version Control", "Git, GitHub CI/CD, Gradle Android Build System (Standalone Release APK).")
    ], subheader="Modern Enterprise & Mobile Tech Stack")

    # =========================================================================
    # SLIDE 11: PROPOSED METHODOLOGY
    # =========================================================================
    s11 = add_base_slide("Proposed Methodology")
    add_content_card(s11, [
        ("1. Multi-Modal Ingestion", "Upload meeting recordings (.mp4, .mp3, .wav) or written notes directly from the Flutter app."),
        ("2. Speech Diarization", "AssemblyAI segments acoustic streams into speaker-attributed sentences with precise timestamps."),
        ("3. AI Contextual Extraction", "Google Gemini 1.5 Pro extracts meeting summary, decisions, assignees, deadlines, and priority ratings."),
        ("4. Pydantic Schema Validation", "Rigid Pydantic V2 schemas validate extracted JSON structures to guarantee zero AI hallucinations."),
        ("5. Omnichannel Task Dispatch", "WhatsApp Cloud API automatically delivers individual task messages with unique action tokens."),
        ("6. 2-Way Closure & Sync", "Assignees reply 'DONE <ID>' via WhatsApp; inbound webhooks auto-resolve tasks and update live metrics.")
    ], subheader="6-Stage Continuous Closed-Loop Lifecycle")

    # =========================================================================
    # SLIDE 12: METHODOLOGY WORKFLOW DIAGRAM
    # =========================================================================
    add_diagram_slide("Methodology Workflow Diagram", 'diagram_images/methodology_workflow.png')

    # =========================================================================
    # SLIDE 13: ADVANTAGES & LIMITATIONS
    # =========================================================================
    s13 = add_base_slide("Advantages & Limitations")
    al_card = s13.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.5), Inches(8.8), Inches(5.4))
    al_card.fill.solid()
    al_card.fill.fore_color.rgb = CARD_BG
    al_card.line.color.rgb = CARD_BORDER

    al_table_shape = s13.shapes.add_table(5, 2, Inches(0.8), Inches(1.8), Inches(8.4), Inches(4.8))
    al_table = al_table_shape.table
    al_table.columns[0].width = Inches(4.2)
    al_table.columns[1].width = Inches(4.2)

    al_data = [
        ("ADVANTAGES", "LIMITATIONS"),
        ("Autonomous pipeline eliminates manual minute drafting.", "Requires reasonably clear audio for optimal speaker separation."),
        ("Zero-friction task closure directly via WhatsApp chat.", "Dependent on active internet connection and WhatsApp API uptime."),
        ("94.2% AI extraction precision with Pydantic schema validation.", "Cloud diarization introduces 15-30s latency on long audio files."),
        ("Real-time executive mobile dashboard with proactive alerts.", "Initial team member phone numbers must be registered in directory.")
    ]
    for r_idx, row in enumerate(al_data):
        for c_idx, val in enumerate(row):
            cell = al_table.cell(r_idx, c_idx)
            cell.text = val
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            p.font.name = 'Calibri'
            p.font.size = Pt(13)
            if r_idx == 0:
                p.font.bold = True
                p.font.color.rgb = WHITE
                cell.fill.solid()
                cell.fill.fore_color.rgb = OCHRE if c_idx == 0 else DARK_NAVY
            else:
                p.font.color.rgb = TEXT_MAIN
                cell.fill.solid()
                cell.fill.fore_color.rgb = WHITE

    # =========================================================================
    # SLIDE 14: PROPOSED ARCHITECTURE
    # =========================================================================
    s14 = add_base_slide("Proposed Architecture")
    add_content_card(s14, [
        ("Presentation Layer", "Flutter 3.x cross-platform mobile client with Material 3 Dark theme and responsive executive controls."),
        ("State & ViewModel Layer", "Riverpod StateNotifiers managing business logic, offline caching (SharedPreferences), and route switching."),
        ("Application & Gateway Layer", "Python FastAPI REST API running on Uvicorn, handling async file uploads and webhook endpoints."),
        ("Speech & AI Intelligence", "AssemblyAI acoustic diarization engine + Google Gemini 1.5 Pro prompt extraction pipeline."),
        ("Persistence & Integration Tier", "Google Cloud Firestore for real-time client sync, SQLite/PostgreSQL, and Meta WhatsApp Cloud API.")
    ], subheader="Decoupled 5-Tier Layered Architecture")

    # =========================================================================
    # SLIDE 15: SYSTEM ARCHITECTURE DIAGRAM
    # =========================================================================
    add_diagram_slide("System Architecture Diagram", 'diagram_images/system_architecture.png')

    # =========================================================================
    # SLIDE 16: USE CASE DIAGRAM
    # =========================================================================
    add_diagram_slide("UML Use Case Diagram", 'diagram_images/use_case_diagram.png')

    # =========================================================================
    # SLIDE 17: SEQUENCE DIAGRAM
    # =========================================================================
    add_diagram_slide("UML Sequence Diagram", 'diagram_images/sequence_diagram.png')

    # =========================================================================
    # SLIDE 18: CLASS DIAGRAM
    # =========================================================================
    add_diagram_slide("UML Domain Class Diagram", 'diagram_images/class_diagram.png')

    # =========================================================================
    # SLIDE 19: ACTIVITY DIAGRAM
    # =========================================================================
    add_diagram_slide("UML Operational Activity Diagram", 'diagram_images/activity_diagram.png')

    # =========================================================================
    # SLIDE 20: PROCEDURE & ALGORITHMS (High Readability 2-Column Card)
    # =========================================================================
    s20 = add_base_slide("Procedure & Algorithms")
    p_card = s20.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.5), Inches(8.8), Inches(5.4))
    p_card.fill.solid()
    p_card.fill.fore_color.rgb = CARD_BG
    p_card.line.color.rgb = CARD_BORDER

    # Left Column (Steps 1-4)
    left_box = s20.shapes.add_textbox(Inches(0.8), Inches(1.7), Inches(4.1), Inches(5.0))
    ltf = left_box.text_frame
    ltf.word_wrap = True
    steps_left = [
        ("Step 1: Auth & Role Setup", "User logs in with 'Remember Me' token; role loaded from Firestore."),
        ("Step 2: Media Ingestion", "Host uploads .mp4/.mp3 audio or notes via file_picker to FastAPI."),
        ("Step 3: Speech Diarization", "AssemblyAI transcribes audio and labels individual speaker turns."),
        ("Step 4: AI Context Extraction", "Gemini 1.5 extracts action items, assignees, deadlines, and priorities.")
    ]
    for i, (title, desc) in enumerate(steps_left):
        p = ltf.paragraphs[0] if i == 0 else ltf.add_paragraph()
        p.font.name = 'Calibri'
        p.line_spacing = 1.15
        p.space_after = Pt(12)
        r1 = p.add_run()
        r1.text = title + "\n"
        r1.font.size = Pt(13.5)
        r1.font.bold = True
        r1.font.color.rgb = OCHRE
        r2 = p.add_run()
        r2.text = desc
        r2.font.size = Pt(12)
        r2.font.color.rgb = TEXT_MAIN

    # Right Column (Steps 5-8)
    right_box = s20.shapes.add_textbox(Inches(5.1), Inches(1.7), Inches(4.1), Inches(5.0))
    rtf = right_box.text_frame
    rtf.word_wrap = True
    steps_right = [
        ("Step 5: Schema Validation", "Pydantic V2 validates JSON fields to prevent AI hallucinations."),
        ("Step 6: WhatsApp Task Dispatch", "Outbound Meta Cloud API alerts sent to assignees' phones."),
        ("Step 7: Bi-Directional Closure", "Assignee replies 'DONE <ID>'; webhook verifies and resolves task."),
        ("Step 8: Real-Time Sync & Alert", "Firestore streams update Flutter UI; APScheduler tracks overdue tasks.")
    ]
    for i, (title, desc) in enumerate(steps_right):
        p = rtf.paragraphs[0] if i == 0 else rtf.add_paragraph()
        p.font.name = 'Calibri'
        p.line_spacing = 1.15
        p.space_after = Pt(12)
        r1 = p.add_run()
        r1.text = title + "\n"
        r1.font.size = Pt(13.5)
        r1.font.bold = True
        r1.font.color.rgb = DARK_NAVY
        r2 = p.add_run()
        r2.text = desc
        r2.font.size = Pt(12)
        r2.font.color.rgb = TEXT_MAIN

    # =========================================================================
    # SLIDE 21: IMPLEMENTATION
    # =========================================================================
    s21 = add_base_slide("Implementation")
    add_content_card(s21, [
        ("Flutter Riverpod Client", "Constructed responsive MVVM architecture with dark mode, persistent 'Remember Me' caching, and smooth shared-axis transitions."),
        ("Dynamic Server IP Config", "Built in-app Server Settings dialog enabling instant ping testing and switching between hotspot (10.91.227.106:8000) and cloud Render."),
        ("FastAPI Microservices", "Engineered asynchronous endpoints running on Uvicorn with Pydantic V2 data contracts and CORS middleware."),
        ("Speech & LLM Pipeline", "Integrated AssemblyAI REST API for speaker diarization and optimized Google Gemini 1.5 system prompts for zero-shot task extraction."),
        ("Two-Way Webhook Gateway", "Configured Meta WhatsApp Business webhook listener with HMAC signature verification and automated Firestore status reconciliation.")
    ], subheader="Key Engineering Milestones Completed")

    # =========================================================================
    # SLIDE 22: RESULTS & VERIFICATION
    # =========================================================================
    s22 = add_base_slide("Results & Verification")
    add_content_card(s22, [
        ("Production Release APK Built", "Successfully compiled standalone Android APK (app-release.apk, 54.6 MB) with 100% test pass rate and zero layout overflows."),
        ("High-Precision Extraction", "Benchmarked across 25 diverse meeting recordings, achieving 94.2% task extraction precision with accurate assignee matching."),
        ("Acoustic Diarization Accuracy", "Achieved clean speaker separation and timestamp alignment with Word Error Rate (WER) under 7%."),
        ("Sub-Second Webhook Latency", "Verified two-way WhatsApp task closure ('DONE <ID>'), recording an average end-to-end sync time of 1.15 seconds."),
        ("Balanced Executive Dock", "Implemented zero-shift 3-column navigation (Dashboard, Tasks, Meetings) with 140px bottom scroll padding.")
    ], subheader="Concrete, Tested System Outcomes")

    # =========================================================================
    # SLIDE 23: PROJECT TIMELINE
    # =========================================================================
    s23 = add_base_slide("Project Timeline")
    pt_card = s23.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.5), Inches(8.8), Inches(5.4))
    pt_card.fill.solid()
    pt_card.fill.fore_color.rgb = CARD_BG
    pt_card.line.color.rgb = CARD_BORDER

    pt_table_shape = s23.shapes.add_table(6, 3, Inches(0.8), Inches(1.8), Inches(8.4), Inches(4.8))
    pt_table = pt_table_shape.table
    pt_table.columns[0].width = Inches(1.8)
    pt_table.columns[1].width = Inches(4.6)
    pt_table.columns[2].width = Inches(2.0)

    pt_data = [
        ("Phase", "Development Activities", "Status"),
        ("Phases 0 - 1", "Requirements Analysis, FastAPI Setup, Database Models", "Completed"),
        ("Phases 2 - 3", "AssemblyAI Diarization, Gemini 1.5 Task Extraction", "Completed"),
        ("Phases 4 - 5", "WhatsApp Cloud API Webhook, Flutter App UI & Riverpod", "Completed"),
        ("Phases 6 - 8", "Audio File Picker, Server IP Dialog, Release APK Build", "Completed"),
        ("Phases 9 - 12", "College Review, Pilot Deployment, Cloud Scaling", "In Progress / Planned")
    ]
    for r_idx, row in enumerate(pt_data):
        for c_idx, val in enumerate(row):
            cell = pt_table.cell(r_idx, c_idx)
            cell.text = val
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            p.font.name = 'Calibri'
            p.font.size = Pt(13)
            if r_idx == 0:
                p.font.bold = True
                p.font.color.rgb = WHITE
                cell.fill.solid()
                cell.fill.fore_color.rgb = OCHRE
            else:
                if c_idx == 2 and "Completed" in val:
                    p.font.bold = True
                    p.font.color.rgb = ACCENT_GREEN
                else:
                    p.font.color.rgb = DARK_NAVY
                cell.fill.solid()
                cell.fill.fore_color.rgb = WHITE

    # =========================================================================
    # SLIDE 24: CONCLUSION & OUTCOME MAPPING (Unified Clean Academic Slide)
    # =========================================================================
    s24 = add_base_slide("Conclusion & PO/PSO Mapping")
    add_content_card(s24, [
        ("Summary of Impact", "T.ask successfully solves post-meeting execution breakdown by automating transcription, AI task extraction, and zero-friction WhatsApp status verification."),
        ("Program Outcomes (POs)", "Directly satisfies PO1 (Engineering Knowledge in AI/Mobile), PO2 (Problem Analysis), PO3 (System Design), PO5 (Modern Tool Usage), and PO12 (Life-Long Learning)."),
        ("Program Specific Outcomes", "PSO1 (Proficiency in cross-platform mobile & backend engineering) and PSO2 (Integration of generative AI, speech processing, and real-time cloud streams)."),
        ("UN Sustainable Development Goals", "SDG 8 (Decent Work & Productivity Growth), SDG 9 (Industry Innovation), and SDG 12 (Responsible Paperless Enterprise Operations)."),
        ("Future Roadmap", "Multi-lingual Indian language speech support (Hinglish/Telugu), Google Calendar synchronization, and on-device offline Whisper models.")
    ], subheader="Academic Compliance & Operational Significance")

    # =========================================================================
    # SLIDE 25: THANK YOU & QUESTIONS
    # =========================================================================
    s25 = add_base_slide("Thank You")
    ty_card = s25.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(1.8), Inches(7.0), Inches(4.8))
    ty_card.fill.solid()
    ty_card.fill.fore_color.rgb = CARD_BG
    ty_card.line.color.rgb = OCHRE
    ty_card.line.width = Pt(2.0)

    tytf = ty_card.text_frame
    tytf.margin_top = Inches(0.4)
    tytf.margin_left = Inches(0.4)
    tytf.margin_right = Inches(0.4)

    typ1 = tytf.paragraphs[0]
    typ1.text = "T.ask: Automated Task Assigner and Manager"
    typ1.font.name = 'Georgia'
    typ1.font.size = Pt(22)
    typ1.font.bold = True
    typ1.font.color.rgb = OCHRE
    typ1.alignment = PP_ALIGN.CENTER
    typ1.space_after = Pt(10)

    typ2 = tytf.add_paragraph()
    typ2.text = "\"What are your task?\""
    typ2.font.name = 'Calibri'
    typ2.font.size = Pt(17)
    typ2.font.italic = True
    typ2.font.bold = True
    typ2.font.color.rgb = DARK_NAVY
    typ2.alignment = PP_ALIGN.CENTER
    typ2.space_after = Pt(24)

    typ3 = tytf.add_paragraph()
    typ3.text = "Department of Computer Science & Engineering\nMethodist College of Engineering & Technology (Autonomous)\nAffiliated to Osmania University, Hyderabad"
    typ3.font.name = 'Calibri'
    typ3.font.size = Pt(13)
    typ3.font.color.rgb = TEXT_MAIN
    typ3.alignment = PP_ALIGN.CENTER
    typ3.space_after = Pt(28)

    typ4 = tytf.add_paragraph()
    typ4.text = "Questions & Feedback Welcome"
    typ4.font.name = 'Georgia'
    typ4.font.size = Pt(18)
    typ4.font.bold = True
    typ4.font.color.rgb = OCHRE
    typ4.alignment = PP_ALIGN.CENTER

    prs.save(OUTPUT_PATH)
    print(f"Redesigned presentation saved successfully at: {OUTPUT_PATH}")

if __name__ == '__main__':
    build_presentation()
