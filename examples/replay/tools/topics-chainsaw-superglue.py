import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mk.py")).read())
YES = {"icon": "check", "title": "YES", "label": ""}
NO = {"icon": "x", "title": "NO", "label": ""}

# ---------- Chainsaw ----------
CW = "https://en.wikipedia.org/wiki/Chainsaw"; CWT = "Chainsaw - Wikipedia"
HC = "https://www.history.com/articles/chainsaw-invention-origins-delivery-labor"; HCT = "Why Was the Chainsaw Invented? - HISTORY"
ask, ask_shots = ASK("Would you have trusted that doctor? Yes or no.", ["no."], {**YES, "label": "Trust him"}, {**NO, "label": "Run"})
out("chainsaw-childbirth.json", {
"ResearchDossier": doss("The chainsaw was invented for childbirth", "In 1777 Sigault performed a symphysiotomy, cutting the woman's pubic cartilage with a small knife without anaesthesia, to widen the pelvis in obstructed childbirth. In the late 18th century (c. 1783-1785) Scottish doctors John Aitken and James Jeffray pioneered chain saws for surgery (symphysiotomy and excision of diseased bone): a fine serrated link chain held between two wooden handles, to make the procedure faster and easier with less damage. Bernhard Heine's hand-cranked osteotome for cutting bone followed around 1830. The first electric chainsaw was made by Stihl in 1926 for log bucking.", "A medical tool that ended up in the forest.", [
  C("c1", "The chainsaw was invented to solve a dangerous problem in childbirth.", [S(HC, HCT, "This tool was invented to solve a dangerous problem in childbirth.")]),
  C("c2", "In a symphysiotomy, doctors cut the woman's pubic cartilage with a small knife, without anesthesia.", [S(HC, HCT, "performed with a small knife without anesthesia")]),
  C("c3", "Chain saws for surgery were pioneered c. 1783-1785 by Scottish doctors John Aitken and James Jeffray.", [S(CW, CWT, "by two Scottish doctors, John Aitken and James Jeffray")]),
  C("c4", "Aitken's saw was a fine serrated link chain held between two wooden handles.", [S(CW, CWT, "a fine serrated link chain held between two wooden handles")]),
  C("c5", "The tool made the procedure faster and easier, and reduced the damage to surrounding tissue.", [S(HC, HCT, "to make the procedure faster and easier")]),
  C("c6", "Bernhard Heine developed a hand-cranked chain osteotome for cutting bone around 1830.", [S(CW, CWT, "developed around 1830")], "medium"),
  C("c7", "The first electric chainsaw was invented by Stihl in 1926, for log bucking.", [S(CW, CWT, "The first electric chainsaw was invented by Stihl in 1926.")])]),
"Script": {"headline": "The Chainsaw Was Made for Childbirth", "cta": "Would you have trusted that doctor?", "beats": [
  B("b1", "hook", [L("l1", "The chainsaw wasn't invented for trees. It was invented for childbirth.", ["childbirth."], ["c1"], 0.35)]),
  B("b2", "history", [L("l2", "In the 1700s, when a baby got stuck, doctors sometimes cut through the cartilage at the front of the pelvis to make room.", ["room."], ["c2"], 0.3),
                      L("l3", "With a small knife. And no anaesthesia.", ["no"], ["c2"], 0.4),
                      L("l4", "Around 1785, two Scottish doctors, John Aitken and James Jeffray, came up with a faster tool.", ["faster"], ["c3"], 0.3),
                      L("l5", "A fine serrated chain, held between two wooden handles.", ["chain,"], ["c4"], 0.3),
                      L("l6", "It cut faster, and did less damage.", ["less"], ["c5"], 0.4)]),
  B("b3", "twist", [L("l7", "Decades later, Bernhard Heine built a hand-cranked version for cutting bone.", ["hand-cranked"], ["c6"], 0.3),
                    L("l8", "The motor only came in 1926, when Stihl made an electric chainsaw for cutting logs.", ["logs."], ["c7"], 0.4)], "drop"),
  ask]},
"Storyboard": {"shots": [
  sh("sh1", "l1", pxb(4206115, "a lumberjack cutting logs with a chainsaw", focusY=0.45)),
  sh("sh2", "l1", icon("baby", "INVENTED FOR CHILDBIRTH", "#FF3B30"), "invented"),
  sh("sh3", "l2", tw("the 1700s:", "a stuck baby", 12)),
  sh("sh3b", "l2", icon("bone", "CUT THROUGH CARTILAGE", "#FF3B30"), "cartilage"),
  sh("sh4", "l3", icon("ban", "NO ANAESTHESIA", "#FF3B30")),
  sh("sh5", "l4", tw("Scotland, around", "1785", 10)),
  sh("sh5b", "l4", icon("stethoscope", "TWO SCOTTISH DOCTORS", "#20FFF6"), "John"),
  sh("sh6", "l5", pxb(4206114, "close-up of a chainsaw chain", "A fine serrated chain")),
  sh("sh7", "l6", icon("timer", "FASTER. LESS DAMAGE.", "#20FFF6")),
  sh("sh8", "l7", broll("Bernhard Heine's Osteotome 9", "Bernhard Heine's chain osteotome", "Heine's osteotome")),
  sh("sh9", "l8", tw("electric chainsaw:", "1926", 10)),
  sh("sh9b", "l8", pxb(4206122, "a chainsaw cutting logs in a forest"), "chainsaw"),
  *ask_shots(10)]},
"PublishCopy": copy("The Chainsaw Was Invented for Childbirth",
 "The chainsaw wasn't invented for trees. It was invented for childbirth.\nWhen a baby got stuck, 18th-century doctors sometimes cut the cartilage at the front of the pelvis with a small knife, with no anaesthesia. Around 1785, Scottish doctors John Aitken and James Jeffray came up with a fine serrated chain between two wooden handles: faster, and less damage. The motor came in 1926.\nSources: Wikipedia (Chainsaw), History.com",
 ["chainsaw", "medicalhistory", "inventions"], ["chainsaw invented for childbirth", "why was the chainsaw invented", "chainsaw history", "symphysiotomy", "John Aitken chainsaw"],
 "The chainsaw wasn't invented for trees. It was invented for childbirth.", "Motion-graphics explainer on the medical origin of the chainsaw.",
 "Would you have trusted that doctor? 😬 Yes or no.", [{"url": CW, "title": "Chainsaw"}, {"url": HC, "title": "Why Was the Chainsaw Invented? (History.com)"}]),
"Review": REV})

# ---------- Super Glue ----------
HV = "https://en.wikipedia.org/wiki/Harry_Coover"; HVT = "Harry Coover - Wikipedia"
LM = "https://lemelson.mit.edu/resources/harry-coover"; LMT = "Harry Coover - Lemelson-MIT"
ask, ask_shots = ASK("Have you ever glued your own fingers together? Be honest.", ["honest."], {**YES, "label": "Guilty"}, {**NO, "label": "Never"})
out("superglue-too-sticky.json", {
"ResearchDossier": doss("Super Glue was rejected for being too sticky", "In 1942 Harry Coover's team at Eastman Kodak was searching for a clear plastic for military use (gun sights per Lemelson-MIT; cockpit covers per Wikipedia). Cyanoacrylates were too sticky and were rejected. In 1951, overseeing research on heat-resistant polymers for jet canopies, Coover met cyanoacrylate again and recognised it as an adhesive needing no heat or pressure to bond. Kodak marketed it in 1958 as Eastman 910, then Super Glue. In the Vietnam War field surgeons sprayed it over wounds to stop bleeding.", "A failure that became the strongest thing in your drawer.", [
  C("c1", "In 1942 Harry Coover's team was looking for a clear plastic for military equipment; cyanoacrylates were too sticky and were rejected.", [S(LM, LMT, "They rejected cyanoacrylates"), S(HV, HVT, "more secure cockpit covers for military planes")]),
  C("c2", "In 1951 Coover was overseeing Kodak chemists investigating heat-resistant polymers for jet canopies.", [S(HV, HVT, "investigating heat-resistant polymers for jet canopies")]),
  C("c3", "Cyanoacrylates required no heat or pressure to bond.", [S(LM, LMT, "they required no heat or pressure to bond")]),
  C("c4", "In 1958 the adhesive went on sale as Eastman 910, then as Super Glue.", [S(HV, HVT, "marketed by Kodak as Eastman 910 and then as Super Glue")]),
  C("c5", "In the Vietnam War, field surgeons sprayed it over open wounds, which stopped bleeding.", [S(LM, LMT, "by spraying it over open wounds, which stopped bleeding instantly")])]),
"Script": {"headline": "Super Glue Was Too Sticky", "cta": "Have you ever glued your fingers together?", "beats": [
  B("b1", "hook", [L("l1", "Super Glue was thrown out for being too sticky.", ["sticky."], ["c1"], 0.35)]),
  B("b2", "history", [L("l2", "In 1942, chemist Harry Coover was looking for a clear plastic for the military.", ["clear"], ["c1"], 0.3),
                      L("l3", "One chemical, cyanoacrylate, glued itself to everything. So it was rejected.", ["rejected."], ["c1"], 0.4),
                      L("l4", "In 1951, Coover was working on heat-resistant jet canopies, and ran into the same chemical again.", ["again."], ["c2"], 0.3),
                      L("l5", "This time he saw what it was. A glue that needed no heat, and no pressure.", ["no"], ["c3"], 0.4)]),
  B("b3", "proof", [L("l6", "In 1958 it finally went on sale. Today, we call it Super Glue.", ["Super"], ["c4"], 0.4)]),
  B("b4", "twist", [L("l7", "And in the Vietnam War, medics sprayed it on wounds to stop the bleeding.", ["bleeding."], ["c5"], 0.4)], "drop"),
  ask]},
"Storyboard": {"shots": [
  sh("sh1", "l1", pxb(5871313, "fingers covered in sticky goo", focusY=0.45)),
  sh("sh2", "l1", icon("trash-2", "REJECTED: TOO STICKY", "#FF3B30"), "thrown"),
  sh("sh3", "l2", tw("Harry Coover,", "1942", 10)),
  sh("sh4", "l2", pxb(36529666, "a gloved hand holding a test tube in a lab"), "chemist"),
  sh("sh5", "l3", tw("cyanoacrylate:", "stuck to everything", 14)),
  sh("sh6", "l4", pxb(16620330, "a fighter jet canopy", "Jet canopy research, 1951")),
  sh("sh6b", "l4", icon("repeat", "THE SAME CHEMICAL", "#FFD400"), "same"),
  sh("sh7", "l5", versus({"icon": "flame", "title": "NO HEAT", "label": ""}, {"icon": "hand", "title": "NO PRESSURE", "label": ""}, "none")),
  sh("sh8", "l6", tw("on sale:", "1958", 10)),
  sh("sh8b", "l6", tw("Eastman 910 →", "Super Glue", 12), "Today,"),
  sh("sh9", "l7", icon("bandage", "SPRAYED ON WOUNDS", "#20FFF6")),
  *ask_shots(10)]},
"PublishCopy": copy("Super Glue Was Rejected for Being Too Sticky",
 "Super Glue was thrown out for being too sticky.\nIn 1942, Harry Coover's team was looking for a clear plastic for the military, and cyanoacrylate glued itself to everything, so it was rejected. In 1951 he met it again while working on jet canopies, and saw a glue that needed no heat and no pressure. It went on sale in 1958.\nSources: Wikipedia (Harry Coover), Lemelson-MIT",
 ["superglue", "inventions", "chemistry"], ["super glue invention", "super glue invented by accident", "Harry Coover", "cyanoacrylate history", "Eastman 910"],
 "Super Glue was thrown out for being too sticky.", "Motion-graphics explainer on how Super Glue was rejected before it was a product.",
 "Have you ever glued your own fingers together? 🙋 Be honest.", [{"url": HV, "title": "Harry Coover"}, {"url": LM, "title": "Harry Coover (Lemelson-MIT)"}]),
"Review": REV})
