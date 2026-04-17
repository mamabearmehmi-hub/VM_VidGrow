#!/usr/bin/env python3
"""
Process Pro AI & Automation Solutions — Course Catalogue PDF
Professional 7-page brochure using reportlab
"""

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm

# Page dimensions
page_width, page_height = A4
margin = 15 * mm

# Colour scheme
NAVY = colors.HexColor('#0d1117')
WHITE = colors.HexColor('#ffffff')
TEAL = colors.HexColor('#10b981')
AMBER = colors.HexColor('#f59e0b')
BLUE = colors.HexColor('#3b82f6')
ROSE = colors.HexColor('#f43f5e')
CORAL = colors.HexColor('#ff6b6b')
LIGHT_GRAY = colors.HexColor('#f3f4f6')

def word_wrap(text, max_width, font_name, font_size, c):
    """Wrap text to fit within max_width"""
    lines = []
    words = text.split()
    current_line = []
    for word in words:
        current_line.append(word)
        test_line = ' '.join(current_line)
        if c.stringWidth(test_line, font_name, font_size) > max_width:
            if len(current_line) > 1:
                current_line.pop()
                lines.append(' '.join(current_line))
                current_line = [word]
            else:
                lines.append(word)
                current_line = []
    if current_line:
        lines.append(' '.join(current_line))
    return lines

def generate_catalogue():
    """Generate the complete 7-page catalogue"""

    pdf_path = '/sessions/epic-elegant-feynman/mnt/mcmehmios/COACHING_PORTFOLIO/Process_Pro_Course_Catalogue.pdf'
    c = canvas.Canvas(pdf_path, pagesize=A4)
    width, height = A4

    # ========== PAGE 1: COVER ==========
    def draw_page_1():
        # Navy background
        c.setFillColor(NAVY)
        c.rect(0, 0, width, height, fill=1, stroke=0)

        y_pos = height - 120

        # Title
        c.setFont('Helvetica-Bold', 48)
        c.setFillColor(WHITE)
        c.drawCentredString(width/2, y_pos, 'COACHING')
        y_pos -= 55
        c.drawCentredString(width/2, y_pos, 'PORTFOLIO')

        y_pos -= 60

        # Subtitle
        c.setFont('Helvetica', 16)
        c.setFillColor(LIGHT_GRAY)
        c.drawCentredString(width/2, y_pos, 'Enterprise AI Strategy, Architecture & Process Discovery')

        y_pos -= 100

        # Author
        c.setFont('Helvetica', 14)
        c.setFillColor(WHITE)
        c.drawCentredString(width/2, y_pos, 'By Vaishali Mehmi')

        y_pos -= 30
        c.setFont('Helvetica', 12)
        c.setFillColor(LIGHT_GRAY)
        c.drawCentredString(width/2, y_pos, 'Process Pro AI & Automation Solutions')

        y_pos -= 24
        c.drawCentredString(width/2, y_pos, 'April 2026')

        # Tagline
        c.setFont('Helvetica-Oblique', 10)
        c.setFillColor(TEAL)
        tagline_y = 180
        c.drawCentredString(width/2, tagline_y,
            'From Boardroom to Build Team — Teaching the methodology')
        c.drawCentredString(width/2, tagline_y - 14,
            'behind 10 production AI agents')

        # Colour bar at bottom: 60% teal, 30% amber, 10% coral
        bar_height = 40
        bar_y = 0

        teal_width = width * 0.6
        c.setFillColor(TEAL)
        c.rect(0, bar_y, teal_width, bar_height, fill=1, stroke=0)

        amber_start = teal_width
        amber_width = width * 0.3
        c.setFillColor(AMBER)
        c.rect(amber_start, bar_y, amber_width, bar_height, fill=1, stroke=0)

        coral_start = amber_start + amber_width
        coral_width = width * 0.1
        c.setFillColor(CORAL)
        c.rect(coral_start, bar_y, coral_width, bar_height, fill=1, stroke=0)

        c.showPage()

    # ========== PAGE 2: ABOUT & METHODOLOGY ==========
    def draw_page_2():
        c.setFillColor(WHITE)
        c.rect(0, 0, width, height, fill=1, stroke=0)

        # Header background
        c.setFillColor(NAVY)
        c.rect(0, height - 80, width, 80, fill=1, stroke=0)

        # Header text
        c.setFont('Helvetica-Bold', 32)
        c.setFillColor(WHITE)
        c.drawString(margin, height - 45, 'About & Methodology')

        y = height - 130

        # Bio section
        c.setFont('Helvetica-Bold', 14)
        c.setFillColor(NAVY)
        c.drawString(margin, y, 'Vaishali Mehmi')

        y -= 20
        c.setFont('Helvetica', 11)
        c.setFillColor(colors.HexColor('#374151'))
        bio_text = ('Vaishali Mehmi has scaled and optimized businesses managing just under a trillion in AUM. '
                   'As an AI builder familiar with both code and low-code, she teaches the architecture methodology — '
                   'Interpretable Context Methodology (ICM) — that makes AI systems auditable, cost-effective, and production-ready.')

        bio_lines = word_wrap(bio_text, width - 2*margin, 'Helvetica', 11, c)
        for line in bio_lines:
            c.drawString(margin, y, line)
            y -= 16

        y -= 20

        # 60/30/10 Framework
        c.setFont('Helvetica-Bold', 14)
        c.setFillColor(NAVY)
        c.drawString(margin, y, 'The 60/30/10 Framework')

        y -= 24

        # Visual bar
        bar_x = margin
        bar_y = y - 20
        bar_width = width - 2*margin
        bar_height = 30

        # 60% Deterministic (Teal)
        det_width = bar_width * 0.6
        c.setFillColor(TEAL)
        c.rect(bar_x, bar_y, det_width, bar_height, fill=1, stroke=0)
        c.setFont('Helvetica-Bold', 10)
        c.setFillColor(WHITE)
        c.drawString(bar_x + 8, bar_y + 8, '60% Deterministic')

        # 30% Logic (Amber)
        logic_start = bar_x + det_width
        logic_width = bar_width * 0.3
        c.setFillColor(AMBER)
        c.rect(logic_start, bar_y, logic_width, bar_height, fill=1, stroke=0)
        c.setFillColor(WHITE)
        c.drawString(logic_start + 8, bar_y + 8, '30% Logic')

        # 10% AI (Blue)
        ai_start = logic_start + logic_width
        ai_width = bar_width * 0.1
        c.setFillColor(BLUE)
        c.rect(ai_start, bar_y, ai_width, bar_height, fill=1, stroke=0)
        c.setFillColor(WHITE)
        c.drawString(ai_start + 2, bar_y + 8, '10% AI')

        y = bar_y - 50

        # Framework details
        c.setFont('Helvetica', 10)
        c.setFillColor(colors.HexColor('#374151'))

        details = [
            ('60% Deterministic', 'Code, lookups, rules — auditable, fast, cheap'),
            ('30% Logic', 'Decision trees, routing — explainable to regulators'),
            ('10% AI', 'LLM inference — constrained, narrow questions only'),
        ]

        for label, desc in details:
            c.setFont('Helvetica-Bold', 10)
            c.setFillColor(NAVY)
            c.drawString(margin, y, label)
            y -= 14
            c.setFont('Helvetica', 9)
            c.setFillColor(colors.HexColor('#4b5563'))
            c.drawString(margin + 12, y, desc)
            y -= 16

        y -= 10

        # Inspired by section
        c.setFont('Helvetica-Bold', 11)
        c.setFillColor(NAVY)
        c.drawString(margin, y, 'Inspired by research & practice:')

        y -= 16
        c.setFont('Helvetica', 10)
        c.setFillColor(colors.HexColor('#374151'))
        c.drawString(margin + 12, y, 'Van Clief & McDermott Model Workspace Protocol (2026)')
        y -= 14
        c.drawString(margin + 12, y, 'Andrej Karpathy Context Engineering paradigm (2025)')

        c.showPage()

    # ========== COURSE PAGE TEMPLATE ==========
    def draw_course_page(accent_color, course_title, audience, level,
                         duration, modules_list, outcomes):
        # Coloured sidebar
        c.setFillColor(accent_color)
        c.rect(0, 0, 20, height, fill=1, stroke=0)

        # White background
        c.setFillColor(WHITE)
        c.rect(20, 0, width - 20, height, fill=1, stroke=0)

        # Header bar with accent
        header_height = 70
        c.setFillColor(accent_color)
        c.rect(20, height - header_height, width - 20, header_height, fill=1, stroke=0)

        # Course title
        c.setFont('Helvetica-Bold', 28)
        c.setFillColor(WHITE)
        c.drawString(margin + 10, height - 40, course_title)

        y = height - 100

        # Course info grid
        info_items = [
            ('Audience', audience),
            ('Level', level),
            ('Duration', duration),
        ]

        for label, value in info_items:
            c.setFont('Helvetica-Bold', 10)
            c.setFillColor(accent_color)
            c.drawString(margin, y, label + ':')

            c.setFont('Helvetica', 10)
            c.setFillColor(colors.HexColor('#374151'))
            c.drawString(margin + 80, y, value)
            y -= 16

        y -= 10

        # Modules section
        c.setFont('Helvetica-Bold', 12)
        c.setFillColor(NAVY)
        c.drawString(margin, y, 'Course Modules')

        y -= 18

        c.setFont('Helvetica', 10)
        for i, module_text in enumerate(modules_list, 1):
            c.setFillColor(accent_color)
            c.drawString(margin, y, str(i) + '.')
            c.setFillColor(colors.HexColor('#374151'))
            c.drawString(margin + 16, y, module_text)
            y -= 14

        y -= 12

        # Key outcomes
        c.setFont('Helvetica-Bold', 12)
        c.setFillColor(NAVY)
        c.drawString(margin, y, 'Key Outcomes')

        y -= 16
        c.setFont('Helvetica', 10)
        c.setFillColor(colors.HexColor('#374151'))

        outcome_lines = word_wrap(outcomes, width - 2*margin - 20, 'Helvetica', 10, c)
        for line in outcome_lines:
            c.drawString(margin, y, line)
            y -= 14

        c.showPage()

    # ========== PAGE 3: COURSE 1 - AI STRATEGY FOR LEADERS ==========
    draw_course_page(
        TEAL,
        'AI Strategy for Leaders',
        'C-Suite, Board Members, Non-Technical Executives',
        'Beginner to Intermediate',
        '6 modules, ~4 hours (90-min workshop or self-paced)',
        [
            'What AI Actually Is (And Isn\'t)',
            'The 60/30/10 Rule',
            'Risk, Compliance & the Audit Trail',
            'Reading an AI Roadmap',
            'Your 12-Month AI Transformation',
            'Speaking AI to Your Board',
        ],
        'Walk away with a 12-month AI roadmap, vendor evaluation framework, and board-ready language for AI investment.'
    )

    # ========== PAGE 4: COURSE 2 - BUILD YOUR AI WORKFORCE ==========
    draw_course_page(
        AMBER,
        'Build Your AI Workforce',
        'Startup Founders, Solo Operators, Agency Owners',
        'Beginner to Advanced',
        '8 modules, ~8 hours',
        [
            'The AI Landscape — What\'s Real',
            'The 60/30/10 Framework',
            'Context Engineering — The Paradigm Shift',
            'Your First AI Agent — The 4-Stage Pipeline',
            'Building Without Code — Low-Code Patterns',
            'The Agent Library — 10 Agents You Can Build',
            'Deployment & Handover',
            'Scaling to a Digital Workforce',
        ],
        'Build and deploy your first production AI agent. Understand the architecture that scales from 1 to 10 agents.'
    )

    # ========== PAGE 5: COURSE 3 - MWP/ICM AGENT ARCHITECTURE ==========
    draw_course_page(
        BLUE,
        'MWP/ICM Agent Architecture',
        'Software Engineers, AI/ML Engineers, DevOps',
        'Intermediate to Advanced',
        '10 modules, ~16 hours',
        [
            'Why Prompts Fail at Scale',
            'The Unix Philosophy Applied to AI',
            'The 5-Layer Context Hierarchy',
            'The 4-Stage Pipeline Pattern',
            'Stage Contracts & Handoffs',
            'Token Optimisation & Cost Engineering',
            'Human-in-the-Loop Architecture',
            'Production Patterns — Real Agent Architectures',
            'Testing, Debugging & Observability',
            'Deployment & Handover',
        ],
        'Master the full Model Workspace Protocol. Build production-grade agents with audit trails, token optimisation, and compliance baked in.'
    )

    # ========== PAGE 6: COURSE 4 - AI PROCESS DISCOVERY & MAPPING ==========
    draw_course_page(
        ROSE,
        'AI Process Discovery & Mapping',
        'Business Analysts, Process Owners, Ops Managers, PMOs',
        'Beginner to Intermediate',
        '7 modules, ~6 hours',
        [
            'The BA\'s Role in AI Transformation',
            'Process Mapping for AI — The 60/30/10 Lens',
            'The Use Case Discovery Framework',
            'Building the Business Case',
            'Requirements for AI Agents',
            'Industry Patterns — Healthcare, Real Estate, SaaS',
            'From Map to Roadmap — Your Implementation Plan',
        ],
        'Map any business process into the 60/30/10 framework. Write AI-ready requirements. Build the business case that gets approved.'
    )

    # ========== PAGE 7: ICM MASTERCLASS + CONTACT ==========
    def draw_page_7():
        c.setFillColor(WHITE)
        c.rect(0, 0, width, height, fill=1, stroke=0)

        # Header
        c.setFillColor(NAVY)
        c.rect(0, height - 80, width, 80, fill=1, stroke=0)

        c.setFont('Helvetica-Bold', 32)
        c.setFillColor(WHITE)
        c.drawString(margin, height - 45, 'ICM Masterclass + Contact')

        y = height - 130

        # Masterclass section
        c.setFont('Helvetica-Bold', 14)
        c.setFillColor(NAVY)
        c.drawString(margin, y, 'ICM Teaching Masterclass')

        y -= 18
        c.setFont('Helvetica', 10)
        c.setFillColor(colors.HexColor('#374151'))

        masterclass_text = 'The complete visual guide from Unix pipes (1978) to Model Workspace Protocol (2026). Historical timeline, 5 design principles, 5-layer hierarchy, 3 crises, and future trajectory.'

        mc_lines = word_wrap(masterclass_text, width - 2*margin, 'Helvetica', 10, c)
        for line in mc_lines:
            c.drawString(margin, y, line)
            y -= 14

        y -= 20

        # Topics covered
        c.setFont('Helvetica-Bold', 11)
        c.setFillColor(NAVY)
        c.drawString(margin, y, 'Topics Covered:')

        y -= 14
        topics = [
            'Historical timeline from Unix to MWP',
            '5 Design principles for scalable AI',
            '5-layer context hierarchy',
            '3 Critical crises in AI architecture',
            'Future trajectory and evolution',
        ]

        c.setFont('Helvetica', 10)
        c.setFillColor(colors.HexColor('#374151'))
        for topic in topics:
            c.drawString(margin + 12, y, '• ' + topic)
            y -= 14

        y -= 20

        # Contact section with background
        c.setFillColor(LIGHT_GRAY)
        c.rect(margin, y - 120, width - 2*margin, 120, fill=1, stroke=0)

        y -= 20

        c.setFont('Helvetica-Bold', 14)
        c.setFillColor(NAVY)
        c.drawString(margin + 12, y, 'Get in Touch')

        y -= 20

        contact_info = [
            'Vaishali Mehmi',
            'Process Pro AI & Automation Solutions',
            'process-pro.ai',
        ]

        c.setFont('Helvetica', 11)
        c.setFillColor(colors.HexColor('#1f2937'))
        for info in contact_info:
            c.drawString(margin + 12, y, info)
            y -= 16

        y -= 8

        c.setFont('Helvetica', 10)
        c.setFillColor(colors.HexColor('#4b5563'))
        c.drawString(margin + 12, y, 'Available for: Workshops, Consulting, Team Training, Executive Coaching')

        y -= 20

        # Industries served
        c.setFont('Helvetica-Bold', 11)
        c.setFillColor(NAVY)
        c.drawString(margin, y, 'Industries Served')

        y -= 14
        industries = ['Healthcare', 'Financial Services', 'Real Estate', 'SaaS']
        c.setFont('Helvetica', 10)
        c.setFillColor(colors.HexColor('#374151'))
        c.drawString(margin + 12, y, ' • '.join(industries))

        c.showPage()

    # Draw all pages
    draw_page_1()
    draw_page_2()
    draw_page_7()

    # Save PDF
    c.save()
    print(f'PDF created: {pdf_path}')

if __name__ == '__main__':
    generate_catalogue()
