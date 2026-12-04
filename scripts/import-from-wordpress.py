# Builds the Valore pages (PageStack page JSON) from the downloaded old site.
# usage: python3 -I build.py <downloaded-html-dir> <site-repo>
import re, json, sys, html as H, itertools
src, repo = sys.argv[1], sys.argv[2]
ids = itertools.count(1)
def nid(p): return f"{p}-{next(ids)}"
SEC = lambda bg='default', pad='normal', anchor='': {"background": bg, "padding": pad, "anchor": anchor}
def node(t, settings, blocks=None, p='s'):
    n = {"id": nid(p), "type": t, "settings": settings}
    if blocks is not None: n["blocks"] = blocks
    return n
def heading(text, level='h2'): return node('heading', {"text": text, "level": level}, p='b')
def para(text, size='normal'): return node('paragraph', {"text": text, "size": size}, p='b')
def button(label, href, style='solid'): return node('button', {"label": label, "href": href, "style": style}, p='b')
def img(src, alt=''): return {"src": src, "alt": alt}
def page(title, desc, sections): return {"title": title, "description": desc, "layout": {"announcement": False}, "sections": sections}
def clean(h):
    h = re.sub(r'<(/?)b>', r'<\1strong>', h)
    h = re.sub(r'<(/?)i>', r'<\1em>', h)
    h = re.sub(r'<h5[^>]*>(.*?)</h5>', r'<p><strong>\1</strong></p>', h, flags=re.S)
    h = re.sub(r'<div[^>]*>(.*?)</div>', r'<p>\1</p>', h, flags=re.S)
    h = re.sub(r'<a [^>]*href="([^"]+)"[^>]*>', r'<a href="\1">', h)
    h = re.sub(r'<(?!/?(p|ul|ol|li|strong|em|a|br)\b)[^>]+>', '', h)
    h = re.sub(r'<(p|ul|ol|li|strong|em|br)\s[^>]*>', r'<\1>', h)
    h = re.sub(r'<br\s*/?>', '<br>', h)
    h = h.replace('\xa0', ' ')
    h = re.sub(r'[ \t]+', ' ', h); h = re.sub(r'\s*\n\s*', '', h)
    h = re.sub(r'<strong><strong>(.*?)</strong></strong>', r'<strong>\1</strong>', h)
    h = re.sub(r'<strong>\s*</strong>|<p>\s*</p>|<em>\s*</em>', '', h)
    h = h.replace('https://www.valorehealthcare.com/expert-witness/', '/').replace('https://www.valorehealthcare.com/', '/')
    return h.strip()

# ---------- Expert witness (home) ----------
cases = json.load(open(f"{src}/cases.json"))
case_nodes = [node('case', {"title": f"<p>{c['case']}</p>", "year": c['year'], "type": c['type'],
                            "t1": c['review'], "t2": c['report'], "t3": c['deposition'], "t4": c['court']}, p='c') for c in cases]
home = page("Expert Witness", "Expert witness services for experienced healthcare practitioners, specialists, and leaders in pharmacy and other healthcare disciplines include, expert witness legal case review, expert report preparation and expert witness testimony within all pharmacy operational and patient care settings.", [
  node('page-header', {"title": "Expert Witness", "eyebrow": "", "intro": "", "align": "center", **SEC('accent', 'compact')}),
  node('content', {"width": "normal", "align": "left", **SEC(anchor='overview')}, [
    para('<ul><li>Early-stage guidance</li><li>Expert evaluation and reports</li><li>Well-crafted testimony</li><li>Plaintiff or defense lawsuits</li></ul>', 'lede'),
    para('<p>Our principle, <a href="/david-kvancz/">David Kvancz, MS, RPh, FASHP</a> and network of pharmacy industry leaders bring more than 35 years of real world experience.</p><p>The experts are actual pharmacy practitioners and accountable pharmacy executives who have <em>“been there, done that”</em> to provide context and perspectives on the issues being litigated.</p><p>We back up decades of experience and insights with comprehensive legal support from skilled preparation to skilled testimony.</p>'),
  ]),
  node('image-text', {"title": "Our Focus", "eyebrow": "", "text": '<p>Valore\'s legal consultation and expert witness services focus on contemporary pharmacy operations/services and medication related litigation including,</p><ul><li>Regulatory &amp; Legislative Issues</li><li>Professional Practice Standards</li><li>Accreditation Standards</li><li>Medication Use System Design / Operation</li><li>Pharmacy Operations, Practice Models &amp; Clinical Services<br><em>(e.g., pharmacy automation, technology and informatics systems utilization)</em></li><li>Opioid Epidemic</li><li>Medication Errors</li><li>Patent Infringement / Trade Secrets</li></ul><p>Are you ready to start building your case? Let’s connect for a preliminary evaluation. <a href="/contact/">Click Here</a> or call <a href="tel:+17143215403">(714) 321-5403</a></p>',
    "image": img('/images/valore/legal-medical.jpg', 'A gavel resting on a stethoscope'), "side": "left", "ratio": "wide", **SEC()}),
  node('cases', {"title": "LITIGATION SUPPORT EXPERIENCE", "eyebrow": "", "intro": "",
    "totals": [
      {"value": "23", "label": "Cases", "lines": "Opioid Litigation – 10\nMalpractice / Negligence / Personal Injury -  6\nFraud Waste & Abuse - 4\nBreach of Contract - 2\nPatent Infringement / Trade Secrets - 1"},
      {"value": "23", "label": "Jurisdictions", "lines": "US District - 7\nState / County - 16"},
      {"value": "56", "label": "Activities", "lines": "Case Review – 23\nExpert Report – 19\nDeposition (Live / Video) - 13\nCourt Appearance - 1"}],
    "columns": ["Case Review", "Expert Report", "Deposition", "Court Appearance"],
    "notes": "<p>(a) As SVP, Visante, Inc.<br>(b) As Sole Proprietor, prior to formation of Valore Healthcare Consulting, LLC in 2015.</p>",
    **SEC('muted')}, case_nodes),
  node('content', {"width": "normal", "align": "left", **SEC()}, [
    heading('Comprehensive Support for your legal matter'),
    para('<p>Valore offers more than exceptional industry experience and knowledge. We partner with our clients to provide guidance and information that is thoughtfully crafted as you build your case, and in the courtroom.</p>'),
    heading('Skilled Preparation', 'h3'),
    para('<ul><li>We conduct a thorough evaluation and investigation of your case and evidence</li><li>Evidence is enhanced with a clear understanding of complex and nuanced information and valuable insights</li><li>Your legal matter is supported with defensible opinions supported by current legal standard, facts, and evidence of the case</li><li>You receive clear and defensible reports using relevant legal terms</li><li>We offer our services with a clear understanding of our independent role in the process and proceedings</li></ul>'),
    heading('Thoughtful Testimony', 'h3'),
    para('<ul><li>We are knowledgeable expert witnesses offering measured, efficient, and effective testimony</li><li>Our testimony puts complex evidence and subtle nuances of the case into terms that are accessible and easy to process within the context of the legal matter</li><li>And offer insights into where the opposing side may not be using proper evidence or methodologies</li><li>During all proceedings we observe and follow applicable ethical standards</li></ul>'),
    para('<p>Our first step is to conduct an exploratory interview to ensure we have a good fit. We provide top value with your investment for a successful outcome of your legal matter. <a href="/contact/">Click here to schedule that first step.</a></p>'),
  ]),
  node('cta', {"title": "KNOWLEDGE. EXPERTISE. SOLUTIONS.", "text": "<p>That’s Value. That’s Valore.</p>", "layout": "center", **SEC('muted')}, [button("LET'S TALK ABOUT YOUR CASE", '/contact/')]),
])

# ---------- Our Team ----------
d = open(f"{src}/david-kvancz.html").read()
labels = [l.strip() for l in re.findall(r'class="fl-accordion-button-label"[^>]*>(.*?)</', d, re.S)]
bodies = re.findall(r'class="fl-accordion-content[^"]*"[^>]*>(.*?)</div>\s*</div>\s*(?=<div class="fl-accordion-item|</div>)', d, re.S)
assert len(labels) == 9 and len(bodies) == 9, (len(labels), len(bodies))
def title_case(s): return s.capitalize() if s.isupper() else s
items = [node('faq-item', {"question": title_case(l), "answer": clean(b)}, p='q') for l, b in zip(labels, bodies)]
bio = re.search(r'Healthcare Consultant</span>.*?<div class="fl-rich-text">(.*?)</div>', d, re.S)
team = page("Our Team", "Valore is lead by its founder and principal consultant, David Kvancz MS, RPh, FASHP, Healthcare Consultant.", [
  node('page-header', {"title": "Our Team", "eyebrow": "", "intro": "", "align": "center", **SEC('accent', 'compact')}),
  node('profile', {"title": "DAVID A. KVANCZ MS, RPh, FASHP", "eyebrow": "Healthcare Consultant", "text": clean(bio.group(1)),
    "image": img('/images/valore/david-kvancz.png', 'David A. Kvancz'), "details": [], **SEC()}),
  node('faq', {"title": "Career highlights and credentials", "eyebrow": "Expertise at the helm", "intro": "", "layout": "stacked", **SEC('muted')}, items[:5]),
  node('faq', {"title": "Professional involvement", "eyebrow": "", "intro": "", "layout": "stacked", **SEC()}, items[5:]),
  node('cta', {"title": "KNOWLEDGE. EXPERTISE. SOLUTIONS.", "text": "<p>That’s Value. That’s Valore.</p>", "layout": "center", **SEC('muted')}, [button("CONTACT US", '/contact/')]),
])

# ---------- Contact ----------
def field(label, kind, required=False, width='full', placeholder=''):
    return node('form-field', {"label": label, "kind": kind, "required": required, "options": [], "placeholder": placeholder, "help": "", "width": width}, p='f')
contact = page("Contact", "Get in touch with Valore Healthcare Consulting about expert witness services, or any other need or inquiry.", [
  node('page-header', {"title": "Contact", "eyebrow": "", "intro": "", "align": "center", **SEC('accent', 'compact')}),
  node("form", {"title": "", "eyebrow": "",
    "intro": "<p>Ready to take that first step in finding out more about Valore Healthcare Consulting's Expert Witness Services?  Or do you have a specific need or inquiry that you would like some more information on?</p><p>We welcome the opportunity to discuss potential areas of collaboration and engagement to produce the results you need for your company.</p><p><strong>Give us call:</strong><br><a href=\"tel:+17143215403\">(714) 321-5403</a></p><p><a href=\"https://www.linkedin.com/company/valore-healthcare-consulting-llc/about/\">CONNECT ON LinkedIn</a></p><p>Valore Healthcare Consulting<br>7850 N. Silverbell Road<br>Suite 114-143<br>Tucson, AZ   85743</p>",
    "formName": "Contact form", "button": "Send my message",
    "success": "<p>Thank you. Your message has been sent, and we will be in touch.</p>", "notice": "", "next": "/thanks/", "layout": "side", **SEC()}, [
      field('First name', 'text', True, 'half'), field('Last name', 'text', True, 'half'),
      field('Email', 'email', True), field('Phone', 'phone'), field('Message', 'textarea', True)]),
])

# ---------- Healthcare consulting (not in the menu on the old site) ----------
def card(title, image, alt): return node('card', {"title": title, "text": "", "image": img(image, alt), "href": "/contact/"}, p='k')
consult = page("Healthcare Consulting", "VALORE HEALTHCARE CONSULTING offers consulting services to improve the understanding of, access to, and safe and effective utilization of pharmaceuticals and the design of medication use systems within all pharmacy programs and patient care settings.", [
  node('hero', {"title": "Prescriptions for Opportunities &amp; Issues in Pharmaceutical Healthcare", "eyebrow": "",
    "text": "<ul><li>Review and diagnose more efficient operational or practice models to increase revenue</li><li>Examine patient care or service delivery quality or outcomes to reduce costs</li><li>Evaluate patient safety or organizational risk for improvements</li><li>Decades of experience to inform the successful outcome of legal matters</li></ul><p><strong>Let VALORE help evaluate your symptoms and deliver the cure.</strong></p>",
    "image": img('/images/valore/conference.png', 'A business team around a conference table'), "layout": "split", "align": "left", **SEC()},
    [button("LET'S TALK ABOUT YOUR PROJECT", '/contact/'), button('Need Expert Witness Support? Learn how we can help.', '/', 'text')]),
  node('cards', {"title": "SOLUTIONS BY INDUSTRY", "eyebrow": "Explore Your Industry",
    "intro": "<p>VALORE HEALTHCARE CONSULTING offers consulting services to improve the understanding of, access to, and safe and effective utilization of pharmaceuticals and the design of medication use systems within all pharmacy programs and patient care settings.</p>",
    "columns": "3", "style": "overlay", **SEC('muted')}, [
      card('HOSPITALS / HEALTH SYSTEMS / IDNs', '/images/valore/busy-nurse-station.jpg', 'A busy nurse station'),
      card('PHARMACEUTICAL / BIOTECH DRUG MANUFACTURERS', '/images/valore/pharma-vials.jpg', 'Vials on a pharmaceutical assembly line'),
      card('PHARMACY AUTOMATION, TECHNOLOGY &amp; INFORMATICS', '/images/valore/pharmacy-automation.jpg', 'Pharmacy automation equipment')]),
  node('image-text', {"title": "Comprehensive Expert Witness Legal Support", "eyebrow": "",
    "text": "<p>Our principle expert and network of healthcare practitioners, specialists and leaders in the pharmacy industry bring over 35 years of real world, hands on experience and insights to your case.</p><p>Valore's specialty is working with lawsuits focused on contemporary pharmacy operations/services and medication related litigation in the pharmaceutical industry.</p><p>Get comprehensive support as we evaluate and enhance the understanding of complex and nuanced information and evidence with clear and defensible insights, opinions, and reports.</p><p>More than expert industry insights, we offer skillfully created testimony as an independent advisor that is accessible and comprehensible in the courtroom and follows current legal standards.</p>",
    "image": img('/images/valore/legal-medical.jpg', 'A gavel resting on a stethoscope'), "side": "left", "ratio": "wide", **SEC()},
    [button('MORE DETAILS ON HOW WE SUPPORT YOUR CASE', '/', 'outline')]),
  node('content', {"width": "normal", "align": "left", **SEC('muted')}, [
    heading('WHY US?'),
    para('<p>Valore offers consulting expertise on contemporary and innovative pharmacy practice models, clinical services, operations and management. We provide this experience and expertise to the pharmaceutical and pharmacy operations technology industries to improve marketplace understanding, access and product positioning. Valore also provides support to the legal profession for expert witness case review and testimony.</p><p>We also offer presentation and publication services to our clients, including professional pharmacy and healthcare organizations, at the local, state and national level.</p>'),
  ]),
  node('cta', {"title": "UNDERSTANDING. KNOWLEDGE. EXPERTISE. SOLUTIONS.", "text": "<p>That's VALUE. That's VALORE.</p>", "layout": "center", **SEC('accent')}, [button("LET'S TALK ABOUT YOUR PROJECT", '/contact/')]),
])

out = f"{repo}/src/content/pages"
for name, p in [("index", home), ("david-kvancz", team), ("contact", contact), ("healthcare-consulting", consult)]:
    open(f"{out}/{name}.json", "w").write(json.dumps(p, indent=2, ensure_ascii=False) + "\n")
print("ok", len(case_nodes), "cases;", [l for l in labels])
