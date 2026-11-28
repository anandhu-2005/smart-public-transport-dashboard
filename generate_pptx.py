"""
SmartTransit Presentation Deck (.pptx) Generator
=================================================
A clean, minimalist 10-slide PowerPoint presentation with:
- Widescreen 16:9 layout (13.333" x 7.5").
- Pure, consistent slide architecture across all 10 slides.
- Light, airy executive background (#F8FAFC) with floating white cards (#FFFFFF).
- Clean, balanced card layout where every point has equal breathing room.
- Dedicated thematic color psychology:
  * Emerald (#059669): Ecological balance, UN SDG 13, decarbonization.
  * Deep Navy (#0F172A): High-contrast titles, structural integrity.
  * Royal Blue (#2563EB): Algorithmic logic, Dijkstra graph search.
  * Amber Gold (#D97706): Economic value, SDG 11.2 transit affordability.
  * Coral Rose (#E11D48): High emissions warning, private car baseline.
  * Indigo (#4F46E5): Systems architecture & software engineering.
- Exactly 3 to 4 concise one-line sentences per slide.
- Zero awkward tables or misaligned elements.
- Professional icon badges and clean typography throughout.
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def build_presentation(output_path="SmartTransit_Presentation.pptx"):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Global Color System (Psychology-Aligned)
    C_BG = RGBColor(248, 250, 252)          # #F8FAFC Base Slate Light
    C_WHITE = RGBColor(255, 255, 255)       # #FFFFFF Clean Card White
    C_BORDER = RGBColor(226, 232, 240)      # #E2E8F0 Subtle divider
    C_TITLE = RGBColor(15, 23, 42)          # #0F172A Deep Navy
    C_BODY = RGBColor(30, 41, 59)           # #1E293B High Contrast Slate
    C_SUBTITLE = RGBColor(100, 116, 139)    # #64748B Muted Slate

    THEMES = {
        "blue": {
            "primary": RGBColor(37, 99, 235),       # #2563EB
            "bg": RGBColor(239, 246, 255),          # #EFF6FF
            "border": RGBColor(191, 219, 254),
            "label": "AI / Routing"
        },
        "emerald": {
            "primary": RGBColor(5, 150, 105),       # #059669
            "bg": RGBColor(236, 253, 245),          # #ECFDF5
            "border": RGBColor(167, 243, 208),
            "label": "Eco / Climate"
        },
        "amber": {
            "primary": RGBColor(217, 119, 6),       # #D97706
            "bg": RGBColor(254, 243, 199),          # #FEF3C7
            "border": RGBColor(253, 230, 138),
            "label": "Fare / Value"
        },
        "rose": {
            "primary": RGBColor(225, 29, 72),       # #E11D48
            "bg": RGBColor(255, 241, 242),          # #FFF1F2
            "border": RGBColor(254, 205, 211),
            "label": "Warning / Baseline"
        },
        "indigo": {
            "primary": RGBColor(79, 70, 229),       # #4F46E5
            "bg": RGBColor(238, 242, 255),          # #EEF2FF
            "border": RGBColor(199, 210, 254),
            "label": "Architecture"
        }
    }

    ICON_SYMBOLS = {
        "target": "[+]",
        "network": "[#]",
        "leaf": "[*]",
        "cpu": "[/]",
        "speed": "[>]",
        "car": "[!]",
        "coins": "[$]",
        "clock": "[@]",
        "map": "[o]",
        "chart": "[%]",
        "globe": "[~]",
        "tree": "[&]",
        "battery": "[^]",
        "check": "[v]",
        "screen": "[=]"
    }

    # Title Slide (Beginning Slide)
    title_slide = prs.slides.add_slide(blank_layout)
    bg_t0 = title_slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg_t0.fill.solid()
    bg_t0.fill.fore_color.rgb = C_BG
    bg_t0.line.fill.background()

    # Project Title Box
    title_box = title_slide.shapes.add_textbox(Inches(0.88), Inches(1.30), Inches(11.55), Inches(1.80))
    tf_th = title_box.text_frame
    tf_th.word_wrap = True
    
    p_badge = tf_th.paragraphs[0]
    p_badge.text = "SMART TRANSIT OPTIMIZATION PLATFORM"
    p_badge.font.name = "Arial"
    p_badge.font.size = Pt(11)
    p_badge.font.bold = True
    p_badge.font.color.rgb = THEMES["blue"]["primary"]

    p_th = tf_th.add_paragraph()
    p_th.text = "Smart Public Transport & Route Optimization System"
    p_th.font.name = "Arial"
    p_th.font.size = Pt(30)
    p_th.font.bold = True
    p_th.font.color.rgb = C_TITLE
    p_th.space_before = Pt(8)

    p_sub = tf_th.add_paragraph()
    p_sub.text = "Algorithmic Graph Routing, Multi-Modal Mobility & Real-Time Climate Impact Analytics"
    p_sub.font.name = "Arial"
    p_sub.font.size = Pt(14)
    p_sub.font.color.rgb = C_SUBTITLE
    p_sub.space_before = Pt(8)

    # Clean Divider Line
    div_line = title_slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.88), Inches(3.30), Inches(11.55), Inches(0.02))
    div_line.fill.solid()
    div_line.fill.fore_color.rgb = C_BORDER
    div_line.line.fill.background()

    # Team Members Section - Normal Clean Text
    names_box = title_slide.shapes.add_textbox(Inches(0.88), Inches(3.60), Inches(11.55), Inches(2.80))
    tf_nm = names_box.text_frame
    tf_nm.word_wrap = True

    p_lbl = tf_nm.paragraphs[0]
    p_lbl.text = "Presented by:"
    p_lbl.font.name = "Arial"
    p_lbl.font.size = Pt(13)
    p_lbl.font.bold = True
    p_lbl.font.color.rgb = C_TITLE

    team_list = [
        "Anandhu Babu, S5AIML",
        "Emmanuel Paul Davis, S5AIML",
        "Jesbin Shaju, S5AIML",
        "Muhammed Sahil Subair, S5AIML",
        "Navnith S, S5AIML"
    ]

    for member in team_list:
        p_m = tf_nm.add_paragraph()
        p_m.text = member
        p_m.font.name = "Arial"
        p_m.font.size = Pt(14)
        p_m.font.color.rgb = C_BODY
        p_m.space_before = Pt(10)

    # 10 Slide Specifications - Uniform, balanced, card-based layout
    slides_config = [
        {
            "num": "01",
            "theme": "blue",
            "category": "Vision & Purpose",
            "title": "Smarter Urban Commutes Through Algorithmic Efficiency",
            "points": [
                ("target", "rose", "Problem Context", "Modern city transit networks are fragmented, leaving commuters guessing on the true cost, time, and environmental impact of their trips."),
                ("network", "blue", "Graph Modeling", "Our platform models city transit as a directed, multi-modal graph to calculate guaranteed optimal travel routes on demand."),
                ("leaf", "emerald", "Sustainability", "Beyond raw routing speed, the engine quantifies real-world carbon emissions to encourage sustainable daily commuter choices."),
                ("cpu", "indigo", "Engineering", "Built with a pure Python object-oriented backend and a zero-dependency interactive visual control console.")
            ],
            "footer": "SmartTransit Research & System Prototype • Graph Theory & Sustainability Engineering"
        },
        {
            "num": "02",
            "theme": "rose",
            "category": "Problem Statement",
            "title": "Urban Gridlock, Hidden Fares, and Unchecked Emissions",
            "points": [
                ("car", "rose", "Routing Blindspots", "Traditional journey planners optimize only for distance or speed while ignoring commuter wallet impact and greenhouse gas footprints."),
                ("chart", "amber", "Emissions Gap", "Private solo cars generate massive carbon emissions and exacerbate urban gridlock compared to high-occupancy transit."),
                ("map", "indigo", "Data Deficit", "Without transparent side-by-side modal tradeoffs, travelers default to convenient but carbon-intensive private vehicles."),
                ("check", "emerald", "System Mission", "SmartTransit bridges this data gap by surfacing instant trade-offs across travel time, ticket price, and ecological impact.")
            ],
            "footer": "Commuter Behavior & Carbon Blindspots • Urban Mobility Economics"
        },
        {
            "num": "03",
            "theme": "blue",
            "category": "Algorithms & Routing",
            "title": "Guaranteed Mathematical Optimality at Scale",
            "points": [
                ("cpu", "blue", "Dijkstra Engine", "The routing core implements Dijkstra's shortest-path algorithm over an adjacency-list graph representing transit stops and route segments."),
                ("speed", "indigo", "Binary Min-Heap", "Using a binary min-heap priority queue, optimal itineraries are resolved with near-instant responsiveness."),
                ("coins", "amber", "Dynamic Weights", "Edge weights dynamically evaluate either travel time in minutes, ticket fare in rupees, distance in kilometers, or CO2 in grams."),
                ("check", "emerald", "Exact Solutions", "Commuters receive deterministic, provably optimal journeys rather than opaque heuristic approximations.")
            ],
            "footer": "Graph Network Architecture • Min-Heap Priority Queue & Deterministic Routing"
        },
        {
            "num": "04",
            "theme": "emerald",
            "category": "Fleet Dynamics",
            "title": "Realistic Multi-Vehicle Dynamics and Tailpipe Factors",
            "points": [
                ("network", "blue", "Fleet Diversity", "Transit links support distinct vehicle profiles: Metro Rail, Electric City Bus, Standard Diesel Bus, and Auto-Rickshaw / Cab."),
                ("leaf", "emerald", "Emission Calibration", "Every vehicle type carries empirically grounded emission factors ranging from 22g CO2/km (EV Bus) to 115g CO2/km (Cabs)."),
                ("coins", "amber", "Pricing Realism", "Realistic fare curves reflect base boarding minimums and distance-scaled rates for accurate budget projections."),
                ("speed", "indigo", "Velocity Profiles", "Speed profiles model express rail lines up to 50 km/h alongside slower urban surface road links down to 25 km/h.")
            ],
            "footer": "Vehicle Parametric Modeling • Multi-Modal Operations & Tailpipe Factors"
        },
        {
            "num": "05",
            "theme": "indigo",
            "category": "Decision Engine",
            "title": "One Origin and Destination, Four Distinct Strategies",
            "points": [
                ("clock", "blue", "Fastest Route", "Minimizes cumulative in-transit duration by prioritizing high-speed Metro corridors for time-sensitive commuters."),
                ("coins", "amber", "Cheapest Route", "Minimizes out-of-pocket ticket expenses by leveraging economical public bus lines for budget-conscious travelers."),
                ("map", "indigo", "Shortest Route", "Selects direct geographic links regardless of vehicle type to minimize physical network wear."),
                ("leaf", "emerald", "Eco-Choice Route", "Identifies the greenest transit chain that minimizes aggregate atmospheric carbon release for climate-conscious citizens.")
            ],
            "footer": "Simultaneous Multi-Criteria Matrix • Commuter Preferences & Trade-Off Analysis"
        },
        {
            "num": "06",
            "theme": "rose",
            "category": "Climate Science",
            "title": "Real-Time Quantification Against Private Vehicle Baselines",
            "points": [
                ("car", "rose", "Automobile Baseline", "The analytics engine compares every transit itinerary directly against a 170g CO2/km private combustion automobile benchmark."),
                ("leaf", "emerald", "Massive Reductions", "Efficient multi-modal journeys routinely achieve 60% to 85% carbon emission reductions across identical urban corridors."),
                ("chart", "blue", "Transparent Auditing", "Emission calculations compute segment-level factors into exact, auditable gram weights without opaque approximations."),
                ("check", "amber", "Empowered Commuters", "Passengers gain immediate visibility into the real climate payoff of stepping onto public transit instead of hailing a solo ride.")
            ],
            "footer": "Empirical Emission Formulas • Private Car Baseline & Decarbonization Metrics"
        },
        {
            "num": "07",
            "theme": "emerald",
            "category": "Global Goals",
            "title": "Engineering Directly for Global Sustainability Targets",
            "points": [
                ("globe", "emerald", "UN SDG 13 (Climate)", "Directly combats greenhouse gas emissions by nudging commuters toward verified low-emission travel corridors."),
                ("network", "blue", "UN SDG 11 (Cities)", "Strengthens public transit adoption to curb roadway congestion and urban air pollution."),
                ("coins", "amber", "SDG Target 11.2", "Evaluates transit accessibility and fare affordability to ensure low-carbon mobility remains equitable for everyone."),
                ("check", "indigo", "Practical Action", "Turns abstract international climate treaties into actionable, measurable everyday transport decisions.")
            ],
            "footer": "United Nations 2030 Agenda • SDG 11 Sustainable Cities & SDG 13 Climate Action"
        },
        {
            "num": "08",
            "theme": "amber",
            "category": "Tangible Impact",
            "title": "Translating Abstract Grams into Human-Scale Metrics",
            "points": [
                ("tree", "emerald", "Urban Tree Equivalent", "Raw CO2 reductions are automatically translated into equivalent days of carbon absorption by mature urban trees."),
                ("battery", "blue", "Device Recharge Power", "Energy savings are converted into tangible figures commuters understand, such as total smartphone charges saved."),
                ("chart", "amber", "Intuitive Framing", "Demystifying carbon figures replaces meaningless scientific notation with intuitive, relatable environmental gains."),
                ("check", "indigo", "Positive Reinforcement", "Everyday travelers feel direct ownership and positive reinforcement for their green commuting habits.")
            ],
            "footer": "Psychology of Green Commuting • Human-Scale Units & Behavioral Nudging"
        },
        {
            "num": "09",
            "theme": "indigo",
            "category": "Architecture & UI",
            "title": "High Performance, Zero Dependencies, Minimalist UI",
            "points": [
                ("screen", "blue", "Pure Python Backend", "The backend runs on a lightweight, custom Python HTTP micro-server with zero bulky third-party framework overhead."),
                ("cpu", "indigo", "Obsidian Theme Console", "The single-page dashboard strictly fits one screen with obsidian aesthetics, golden accents, and zero emojis."),
                ("map", "emerald", "HTML5 Canvas Engine", "An HTML5 canvas renders an interactive transit map with interactive zoom, pan, node dragging, and path-tracing animations."),
                ("speed", "amber", "Seamless UX Flow", "Dynamic origin-destination swapping and unified criteria cards make routing instant and frictionless.")
            ],
            "footer": "Software Engineering & UX Design • Vanilla Architecture & 60 FPS Canvas"
        },
        {
            "num": "10",
            "theme": "emerald",
            "category": "Summary & Takeaways",
            "title": "Empowering Commuters and Cities with Transparent Data",
            "points": [
                ("check", "emerald", "Dual Optimization", "SmartTransit proves that route planning can optimize for personal convenience and global climate health at the same time."),
                ("chart", "amber", "Informed Commuting", "By making emissions visible alongside fares and minutes, commuters are naturally guided toward lower-carbon choices."),
                ("speed", "blue", "High Efficiency", "Fast Dijkstra shortest-path calculations deliver instant, provably optimal journeys without bloated external dependencies."),
                ("globe", "indigo", "Real-World Impact", "A working, practical model showing how smart urban algorithms turn UN SDG targets into everyday commuter reality.")
            ],
            "footer": "Executive Conclusion • Measurable Climate Impact & Ready-to-Deploy Architecture"
        }
    ]

    for data in slides_config:
        slide = prs.slides.add_slide(blank_layout)
        th = THEMES[data["theme"]]

        # 1. Slide Canvas Background (Pristine Light Slate)
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = C_BG
        bg.line.fill.background()

        # 2. Header Category Badge (Left)
        badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.88), Inches(0.55), Inches(2.40), Inches(0.36))
        badge.fill.solid()
        badge.fill.fore_color.rgb = th["bg"]
        badge.line.color.rgb = th["border"]
        badge.line.width = Pt(1)
        tf_b = badge.text_frame
        tf_b.word_wrap = True
        tf_b.margin_top = Pt(3)
        tf_b.margin_left = Pt(8)
        p_b = tf_b.paragraphs[0]
        p_b.text = f"SLIDE {data['num']}  |  {data['category'].upper()}"
        p_b.font.name = "Arial"
        p_b.font.size = Pt(9.5)
        p_b.font.bold = True
        p_b.font.color.rgb = th["primary"]

        # 3. Slide Title
        t_box = slide.shapes.add_textbox(Inches(0.86), Inches(1.05), Inches(11.6), Inches(0.75))
        tf_t = t_box.text_frame
        tf_t.word_wrap = True
        p_t = tf_t.paragraphs[0]
        p_t.text = data["title"]
        p_t.font.name = "Arial"
        p_t.font.size = Pt(22)
        p_t.font.bold = True
        p_t.font.color.rgb = C_TITLE

        # 4. Harmonious 4-Card Stack Layout
        # Full width, generous margins, perfectly aligned
        full_w = 11.55
        start_x = 0.88
        start_y = 1.95
        card_h = 1.05
        gap = 0.16

        for i, (sym_key, point_theme, label, text) in enumerate(data["points"]):
            y = start_y + i * (card_h + gap)
            pth = THEMES[point_theme]

            # Crisp White Card Container
            card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(start_x), Inches(y), Inches(full_w), Inches(card_h))
            card.fill.solid()
            card.fill.fore_color.rgb = C_WHITE
            card.line.color.rgb = C_BORDER
            card.line.width = Pt(1)

            # Left Color Tag Bar
            tag_bar = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(start_x + 0.14), Inches(y + 0.18), Inches(0.08), Inches(0.69))
            tag_bar.fill.solid()
            tag_bar.fill.fore_color.rgb = pth["primary"]
            tag_bar.line.fill.background()

            # Circular Icon Badge
            icon_shape = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(start_x + 0.36), Inches(y + 0.28), Inches(0.48), Inches(0.48))
            icon_shape.fill.solid()
            icon_shape.fill.fore_color.rgb = pth["bg"]
            icon_shape.line.color.rgb = pth["border"]
            icon_shape.line.width = Pt(1)
            tf_ic = icon_shape.text_frame
            tf_ic.margin_left = Pt(0)
            tf_ic.margin_right = Pt(0)
            tf_ic.margin_top = Pt(3)
            p_ic = tf_ic.paragraphs[0]
            p_ic.alignment = PP_ALIGN.CENTER
            p_ic.text = ICON_SYMBOLS.get(sym_key, "[*]")
            p_ic.font.name = "Courier New"
            p_ic.font.size = Pt(11)
            p_ic.font.bold = True
            p_ic.font.color.rgb = pth["primary"]

            # Topic Label Pill
            lbl_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(start_x + 0.98), Inches(y + 0.32), Inches(1.90), Inches(0.40))
            lbl_box.fill.solid()
            lbl_box.fill.fore_color.rgb = pth["bg"]
            lbl_box.line.color.rgb = pth["border"]
            lbl_box.line.width = Pt(0.75)
            tf_lbl = lbl_box.text_frame
            tf_lbl.word_wrap = True
            tf_lbl.margin_top = Pt(4)
            tf_lbl.margin_left = Pt(6)
            p_l = tf_lbl.paragraphs[0]
            p_l.text = label
            p_l.font.name = "Arial"
            p_l.font.size = Pt(9.5)
            p_l.font.bold = True
            p_l.font.color.rgb = pth["primary"]
            p_l.alignment = PP_ALIGN.CENTER

            # Main Sentence Text Box
            tb = slide.shapes.add_textbox(Inches(start_x + 3.02), Inches(y + 0.12), Inches(full_w - 3.20), Inches(card_h - 0.24))
            tf = tb.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = text
            p.font.name = "Arial"
            p.font.size = Pt(12)
            p.font.color.rgb = C_BODY
            p.alignment = PP_ALIGN.LEFT

        # 5. Footer Line
        foot_box = slide.shapes.add_textbox(Inches(0.88), Inches(6.88), Inches(11.55), Inches(0.35))
        tf_f = foot_box.text_frame
        p_f = tf_f.paragraphs[0]
        p_f.text = data["footer"]
        p_f.font.name = "Arial"
        p_f.font.size = Pt(9.5)
        p_f.font.color.rgb = C_SUBTITLE

    prs.save(output_path)
    print(f"Presentation successfully compiled to {output_path}")

if __name__ == "__main__":
    build_presentation("SmartTransit_Presentation.pptx")
