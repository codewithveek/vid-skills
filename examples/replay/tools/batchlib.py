YES = {"icon": "check", "title": "YES", "label": ""}
NO = {"icon": "x", "title": "NO", "label": ""}
def side(icon_, title, label=""): return {"icon": icon_, "title": title, "label": label}
def W(slug): return f"https://en.wikipedia.org/wiki/{slug}", f"{slug.replace('_', ' ')} - Wikipedia"
def video(name, topic, summary, angle, claims, headline, lines, q, qemph, left, right, shots, title, desc, tags, kw, hook, alt, srcs):
    ask, ask_shots = ASK(q, qemph, left, right)
    beats = [B("b1", "hook", lines[:1])]
    beats.append(B("b2", "history", lines[1:-2]))
    beats.append(B("b4", "twist", lines[-2:], "drop"))
    beats.append(ask)
    n = len(shots) + 1
    out(name, {"ResearchDossier": doss(topic, summary, angle, claims),
               "Script": {"headline": headline, "cta": q, "beats": beats},
               "Storyboard": {"shots": shots + ask_shots(n)},
               "PublishCopy": copy(title, desc + "\nSources: " + " ".join(u for u, _ in srcs), tags, kw, hook, alt, q, [{"url": u, "title": t} for u, t in srcs]),
               "Review": REV})

