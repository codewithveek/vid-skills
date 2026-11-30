import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mk.py")).read())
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
               "PublishCopy": copy(title, desc + "\nSources: " + ", ".join(t for _, t in srcs), tags, kw, hook, alt, q, [{"url": u, "title": t} for u, t in srcs]),
               "Review": REV})

# 1 Kleenex
U, T = W("Kleenex")
video("kleenex-makeup.json", "Kleenex was made for makeup", "Kleenex began in WWI when the Cellucotton Company developed a crepe paper gas mask filter. The 1924 product was called Kleenex and marketed as a cold cream remover. By the 1930s it was marketed with the slogan 'Don't Carry a Cold in Your Pocket', and its use as a disposable handkerchief became predominant.", "Customers turned a makeup wipe into a tissue.", [
  C("c1", "Kleenex began during the First World War when the Cellucotton Company developed a crepe paper gas mask filter.", [S(U, T, "developed a crepe paper gas mask filter")]),
  C("c2", "The 1924 product was called Kleenex and marketed as a cold cream remover.", [S(U, T, "marketed as a cold cream remover")]),
  C("c3", "By the 1930s Kleenex was marketed with the slogan 'Don't Carry a Cold in Your Pocket', and its use as a disposable handkerchief became predominant.", [S(U, T, "Don't Carry a Cold in Your Pocket")])],
  "Kleenex Was Made for Makeup", [
  L("l1", "Kleenex wasn't made for your nose. It was made for your makeup.", ["makeup."], ["c2"], 0.35),
  L("l2", "During World War One, its maker developed a soft crepe paper for gas mask filters.", ["gas"], ["c1"], 0.3),
  L("l3", "In 1924, they turned it into Kleenex, and sold it to wipe off cold cream.", ["cold"], ["c2"], 0.4),
  L("l4", "But that's not how most people ended up using it.", ["not"], ["c3"], 0.3),
  L("l5", "By the 1930s, the slogan was: Don't carry a cold in your pocket.", ["cold"], ["c3"], 0.3),
  L("l6", "The handkerchief job took over. The makeup job was mostly forgotten.", ["forgotten."], ["c3"], 0.4)],
  "Do you still call every tissue a Kleenex? Yes or no.", ["no."], YES, NO, [
  sh("sh1", "l1", pxb(9246297, "a woman wiping lipstick off with a tissue", focusY=0.4)),
  sh("sh2", "l2", tw("World War One:", "gas mask filters", 12)),
  sh("sh3", "l3", tw("Kleenex, launched:", "1924", 10)),
  sh("sh4", "l3", pxb(9246298, "a woman wiping her face with a cloth", "Made to remove cold cream"), "wipe"),
  sh("sh5", "l4", pxb(4113973, "a man with a cold, tissue box beside him")),
  sh("sh6", "l5", tw("1930s slogan:", "Don't carry a cold in your pocket", 16)),
  sh("sh7", "l6", pxb(39071419, "a tissue box on a table")),
  sh("sh7b", "l6", icon("sparkles", "THE MAKEUP JOB, FORGOTTEN", "#FFD400"), "makeup")],
  "Kleenex Was Invented to Remove Makeup",
  "Kleenex wasn't made for your nose. It was made for your makeup.\nIt grew out of a crepe paper developed for World War One gas mask filters. In 1924 it was sold as Kleenex, to wipe off cold cream. By the 1930s, the ads said \"Don't carry a cold in your pocket\", and the handkerchief job took over.",
  ["kleenex", "inventions", "history"], ["kleenex history", "kleenex invented for makeup", "why is kleenex called kleenex", "cold cream remover", "tissue history"],
  "Kleenex wasn't made for your nose. It was made for your makeup.", "Motion-graphics explainer on how Kleenex started as a makeup remover.", [(U, T)])

# 2 Tomato
U, T = W("Nix_v._Hedden")
video("tomato-vegetable-court.json", "The Supreme Court ruled tomatoes are vegetables", "The Tariff Act of 1883 required a tax on imported vegetables but not fruit. John Nix & Co., a New York produce firm, sued collector Edward Hedden to recover duties, arguing tomatoes are fruit. On May 10, 1893, the Supreme Court, in a unanimous opinion by Justice Horace Gray, held tomatoes are vegetables because they are usually eaten as a main course rather than as dessert.", "Botany lost to dinner.", [
  C("c1", "The Tariff Act of 1883 required a tax on imported vegetables, but not fruit.", [S(U, T, "requiring a tax to be paid on imported vegetables, but not fruit.")]),
  C("c2", "John Nix & Co. sued the Collector of the Port of New York, Edward Hedden, to recover duties, arguing tomatoes are fruit.", [S(U, T, "Nix")]),
  C("c3", "On May 10, 1893, the Supreme Court unanimously ruled tomatoes are vegetables, as they are usually eaten as a main course instead of as dessert.", [S(U, T, "were usually eaten as a main course instead of being eaten as a dessert")])],
  "Court Ruled Tomatoes Are Vegetables", [
  L("l1", "A tomato is a fruit. The US Supreme Court said it's a vegetable.", ["vegetable."], ["c3"], 0.35),
  L("l2", "In 1883, America put a tax on imported vegetables, but not on fruit.", ["fruit."], ["c1"], 0.3),
  L("l3", "A New York produce firm, John Nix and Company, sued to get its tomato tax back.", ["back."], ["c2"], 0.3),
  L("l4", "Their argument: botanically, a tomato is a fruit.", ["fruit."], ["c2"], 0.4),
  L("l5", "In 1893, the Supreme Court ruled against them. Unanimously.", ["Unanimously."], ["c3"], 0.3),
  L("l6", "People eat tomatoes with the main course, not for dessert. So for tax, it's a vegetable.", ["vegetable."], ["c3"], 0.4)],
  "Fruit or vegetable? Pick one.", ["one."], side("apple", "FRUIT"), side("carrot", "VEGETABLE"), [
  sh("sh1", "l1", pxb(30309038, "ripe tomatoes on the vine", focusY=0.45)),
  sh("sh2", "l1", versus(side("apple", "FRUIT", "Botany"), side("carrot", "VEGETABLE", "Supreme Court"), "right"), "Supreme"),
  sh("sh3", "l2", tw("tariff on vegetables:", "1883", 10)),
  sh("sh4", "l3", pxb(31325636, "a bunch of red tomatoes")),
  sh("sh5", "l4", icon("leaf", "BOTANICALLY A FRUIT", "#20FFF6")),
  sh("sh6", "l5", pxb(6077189, "a judge's gavel", "Supreme Court, 1893")),
  sh("sh7", "l6", icon("utensils", "MAIN COURSE, NOT DESSERT", "#FFD400"))],
  "The Supreme Court Ruled Tomatoes Are Vegetables",
  "A tomato is a fruit. The US Supreme Court said it's a vegetable.\nIn 1883 the US taxed imported vegetables but not fruit. A New York produce firm, John Nix & Co., sued to get its tomato tax back, arguing tomatoes are botanically fruit. In 1893 the Supreme Court ruled against them unanimously: people eat tomatoes with the main course, not for dessert.",
  ["tomato", "supremecourt", "foodfacts"], ["is a tomato a fruit", "Nix v. Hedden", "tomato vegetable supreme court", "tomato fruit or vegetable", "1893 tomato ruling"],
  "A tomato is a fruit. The US Supreme Court said it's a vegetable.", "Motion-graphics explainer on the 1893 Supreme Court case that made tomatoes vegetables.", [(U, T)])

# 3 Jaffa Cakes
U, T = W("Jaffa_Cakes")
video("jaffa-cakes-court.json", "A court had to decide if Jaffa Cakes are cakes", "In the UK, VAT is payable on chocolate-covered biscuits but not on cakes. In 1991 a VAT tribunal heard whether Jaffa Cakes were cakes or biscuits. McVitie's produced a 12-inch Jaffa Cake and argued cakes harden when stale while biscuits go soft. The tribunal ruled Jaffa Cakes were legally cakes.", "A tax case settled by staleness.", [
  C("c1", "VAT is payable on chocolate-covered biscuits, but not on cakes.", [S(U, T, "VAT is payable on chocolate-covered biscuits, but not on cakes of any kind.")]),
  C("c2", "In 1991 a VAT tribunal heard the case; McVitie's produced a 12-inch Jaffa Cake.", [S(U, T, "McVitie's produced a 12-inch Jaffa Cake")]),
  C("c3", "McVitie's argued cakes harden as they go stale while biscuits go soft; the tribunal ruled Jaffa Cakes were legally cakes.", [S(U, T, "cakes harden as they go stale while biscuits go soft")])],
  "A Court Decided Jaffa Cakes Are Cakes", [
  L("l1", "A British court had to decide if Jaffa Cakes are cakes or biscuits.", ["biscuits."], ["c2"], 0.35),
  L("l2", "It's about tax. In the UK, chocolate-covered biscuits carry VAT. Cakes don't.", ["don't."], ["c1"], 0.3),
  L("l3", "In 1991, the question went to a VAT tribunal.", ["tribunal."], ["c2"], 0.3),
  L("l4", "McVitie's even made a twelve-inch Jaffa Cake, to show that size doesn't matter.", ["twelve-inch"], ["c2"], 0.4),
  L("l5", "Their key argument: cakes go hard when they go stale. Biscuits go soft.", ["soft."], ["c3"], 0.3),
  L("l6", "Jaffa Cakes go hard. So the tribunal ruled they're cakes.", ["cakes."], ["c3"], 0.4)],
  "Cake or biscuit? One word.", ["word."], side("cake-slice", "CAKE"), side("cookie", "BISCUIT"), [
  sh("sh1", "l1", pxb(12336410, "a bowl of chocolate-covered biscuits", focusY=0.5)),
  sh("sh2", "l1", versus(side("cake-slice", "CAKE"), side("cookie", "BISCUIT"), "none"), "cakes"),
  sh("sh3", "l2", versus(side("cookie", "BISCUIT", "Taxed"), side("cake-slice", "CAKE", "Tax-free"), "none")),
  sh("sh4", "l3", tw("VAT tribunal:", "1991", 10)),
  sh("sh5", "l4", stat("12 in", "the giant Jaffa Cake made for the case", "c2")),
  sh("sh6", "l5", versus(side("cake-slice", "STALE CAKE", "Goes hard"), side("cookie", "STALE BISCUIT", "Goes soft"), "none")),
  sh("sh7", "l6", pxb(6077189, "a judge's gavel", "Ruled: cake"))],
  "A UK Court Had to Decide If Jaffa Cakes Are Cakes",
  "A British court had to decide if Jaffa Cakes are cakes or biscuits.\nIn the UK, chocolate-covered biscuits carry VAT and cakes don't. At a 1991 VAT tribunal, McVitie's made a 12-inch Jaffa Cake and argued that stale cakes go hard while stale biscuits go soft. Jaffa Cakes go hard, so the tribunal ruled they're cakes.",
  ["jaffacakes", "cakeorbiscuit", "ukfood"], ["are jaffa cakes cakes or biscuits", "jaffa cake VAT case", "jaffa cakes tribunal 1991", "cake or biscuit test", "McVitie's jaffa cake"],
  "A British court had to decide if Jaffa Cakes are cakes or biscuits.", "Motion-graphics explainer on the 1991 Jaffa Cakes VAT tribunal.", [(U, T)])

# 4 Pringles
U, T = W("Pringles")
video("pringles-not-crisps.json", "Pringles argued they aren't potato crisps", "Pringles have about 42% potato content, the remainder being wheat starch and flours (corn and rice) with vegetable oils and seasoning. In the UK potato crisps carry VAT. A VAT tribunal ruled against Procter & Gamble, but in July 2008 the High Court accepted that Pringles were not crisps, partly because the shape is not found in nature. In May 2009 the Court of Appeal reversed that. Inventor Fredric Baur's children placed part of his ashes in a Pringles can in his grave.", "A snack that argued it wasn't a snack.", [
  C("c1", "Pringles have about 42% potato content, the rest being wheat starch and corn and rice flours with oil and seasoning.", [S(U, T, "about 42% potato content")]),
  C("c2", "In July 2008 the High Court accepted Procter & Gamble's argument that Pringles were not crisps, partly because their shape is not found in nature.", [S(U, T, "not found in nature")]),
  C("c3", "In May 2009 the Court of Appeal reversed the earlier decision.", [S(U, T, "In May 2009, the Court of Appeal reversed the earlier decision.")]),
  C("c4", "Part of inventor Fredric Baur's ashes were buried in a Pringles can.", [S(U, T, "placing part of his cremated remains in a Pringles container")])],
  "Pringles Said They Aren't Crisps", [
  L("l1", "Pringles went to court to argue they aren't potato crisps.", ["aren't"], ["c2"], 0.35),
  L("l2", "In the UK, potato crisps are taxed. So this was worth a lot of money.", ["taxed."], ["c2"], 0.3),
  L("l3", "And Pringles are only about forty-two percent potato. The rest is mostly wheat, corn and rice.", ["forty-two"], ["c1"], 0.3),
  L("l4", "In 2008, the High Court agreed. Their shape isn't found in nature, so they're not crisps.", ["nature,"], ["c2"], 0.4),
  L("l5", "In 2009, the Court of Appeal reversed it. Pringles are crisps. Taxed.", ["reversed"], ["c3"], 0.4),
  L("l6", "And the man who designed the can? Part of his ashes were buried in one.", ["ashes"], ["c4"], 0.4)],
  "Crisp or not a crisp? Vote below.", ["below."], side("check", "CRISP"), side("x", "NOT A CRISP"), [
  sh("sh1", "l1", pxb(14407522, "a can of Pringles", focusY=0.45)),
  sh("sh2", "l2", icon("receipt", "CRISPS ARE TAXED", "#FFD400")),
  sh("sh3", "l3", stat("42%", "potato in a Pringle", "c1")),
  sh("sh4", "l4", pxb(18961897, "stacked saddle-shaped crisps", "Not found in nature?")),
  sh("sh5", "l5", tw("Court of Appeal, 2009:", "crisps", 10)),
  sh("sh6", "l6", pxb(6941047, "a pile of golden crisps")),
  sh("sh6b", "l6", icon("cylinder", "BURIED IN A PRINGLES CAN", "#FF3B30"), "Part")],
  "Pringles Went to Court to Prove They Aren't Crisps",
  "Pringles went to court to argue they aren't potato crisps.\nIn the UK, crisps are taxed, and Pringles are only about 42% potato. In 2008 the High Court agreed they weren't crisps, partly because their shape isn't found in nature. In 2009 the Court of Appeal reversed it. And part of the inventor's ashes were buried in a Pringles can.",
  ["pringles", "crisps", "foodfacts"], ["are pringles crisps", "pringles VAT case", "pringles 42% potato", "pringles court of appeal", "pringles inventor buried in can"],
  "Pringles went to court to argue they aren't potato crisps.", "Motion-graphics explainer on the UK Pringles VAT case.", [(U, T)])

# 5 Coca-Cola
U, T = W("Coca-Cola")
video("coca-cola-medicine.json", "Coca-Cola was sold as a medicine", "Pemberton's French Wine Coca was a nerve tonic. In 1886, when Atlanta and Fulton County passed prohibition legislation, Pemberton developed Coca-Cola as a non-alcoholic version. It was first sold at Jacob's Pharmacy in Atlanta on May 8, 1886, at five cents a glass. Pemberton claimed it cured morphine addiction, indigestion, nerve disorders, headaches and impotence. The name refers to coca leaves and kola nuts. In 1888 Asa Griggs Candler bought the rights.", "A pharmacy tonic that became a soft drink.", [
  C("c1", "Pemberton's French Wine Coca was a nerve tonic; when Atlanta passed prohibition in 1886, he developed Coca-Cola as a non-alcoholic version.", [S(U, T, "a non-alcoholic version of Pemberton's French Wine Coca")]),
  C("c2", "Coca-Cola was first sold at Jacob's Pharmacy in Atlanta on May 8, 1886, at five cents a glass.", [S(U, T, "at Jacob's Pharmacy in Atlanta, Georgia, on May 8, 1886")]),
  C("c3", "Pemberton claimed it cured morphine addiction, indigestion, nerve disorders, headaches and impotence.", [S(U, T, "morphine addiction, indigestion, nerve disorders, headaches, and impotence")]),
  C("c4", "The name refers to coca leaves and kola nuts.", [S(U, T, "coca leaves and kola nuts")]),
  C("c5", "In 1888 Pemberton sold the ownership rights to businessman Asa Griggs Candler.", [S(U, T, "sold the ownership rights to Asa Griggs Candler")])],
  "Coca-Cola Started as a Medicine", [
  L("l1", "Coca-Cola was first sold as a medicine.", ["medicine."], ["c3"], 0.35),
  L("l2", "It started as a wine. John Pemberton's French Wine Coca, sold as a nerve tonic.", ["tonic."], ["c1"], 0.3),
  L("l3", "In 1886, Atlanta banned alcohol. So Pemberton made a version without it.", ["without"], ["c1"], 0.3),
  L("l4", "On May 8, 1886, it went on sale at Jacob's Pharmacy in Atlanta. Five cents a glass.", ["Pharmacy"], ["c2"], 0.4),
  L("l5", "He claimed it cured headaches, indigestion, nerve disorders, even morphine addiction.", ["morphine"], ["c3"], 0.4),
  L("l6", "And the name? Its two key ingredients. Coca leaves, and kola nuts.", ["kola"], ["c4"], 0.3),
  L("l7", "In 1888, businessman Asa Candler bought the rights.", ["Candler"], ["c5"], 0.4)],
  "Coke or Pepsi? Pick one.", ["one."], side("cup-soda", "COKE"), side("cup-soda", "PEPSI"), [
  sh("sh1", "l1", pxb(15574137, "a vintage Coca-Cola glass bottle", focusY=0.45)),
  sh("sh2", "l1", icon("pill", "SOLD AS MEDICINE", "#FF3B30"), "medicine."),
  sh("sh3", "l2", pxb(14837988, "antique apothecary bottles", "A nerve tonic")),
  sh("sh4", "l3", icon("wine-off", "ATLANTA BANS ALCOHOL, 1886", "#FFD400")),
  sh("sh5", "l4", tw("first glass, May 8, 1886:", "5¢", 10)),
  sh("sh6", "l4", pxb(10051525, "an antique pharmacy cabinet", "Jacob's Pharmacy, Atlanta"), "Pharmacy"),
  sh("sh7", "l5", icon("stethoscope", "CURES EVERYTHING?", "#20FFF6")),
  sh("sh8", "l6", versus(side("leaf", "COCA", "Leaves"), side("nut", "KOLA", "Nuts"), "none")),
  sh("sh9", "l7", pxb(15205136, "glasses of Coca-Cola"))],
  "Coca-Cola Started as a Medicine",
  "Coca-Cola was first sold as a medicine.\nIt began as John Pemberton's French Wine Coca, a nerve tonic. When Atlanta banned alcohol in 1886, he made a version without it, first sold at Jacob's Pharmacy on May 8, 1886, for five cents a glass. He claimed it cured headaches, indigestion and even morphine addiction.",
  ["cocacola", "history", "pharmacy"], ["coca cola started as medicine", "coca cola history", "John Pemberton", "French Wine Coca", "Jacob's Pharmacy 1886"],
  "Coca-Cola was first sold as a medicine.", "Motion-graphics explainer on Coca-Cola's origin as a patent medicine.", [(U, T)])

# 6 Microwave
U, T = W("Microwave_oven"); U2, T2 = W("Percy_Spencer")
video("microwave-candy-bar.json", "A melted candy bar gave us the microwave", "In 1945 Percy Spencer, an engineer at Raytheon, noticed that microwaves from an active radar set had started to melt a candy bar in his pocket (according to legend). The first food deliberately cooked was popcorn; the second was an egg, which exploded in a co-worker's face. Raytheon filed a patent on October 8, 1945. In 1947 Raytheon built the Radarange, the first commercially available microwave oven, almost 1.8 m tall and 340 kg.", "A radar accident in your kitchen.", [
  C("c1", "In 1945 Percy Spencer at Raytheon noticed microwaves from an active radar set had started to melt a candy bar in his pocket; the story is told as legend.", [S(U, T, "started to melt a candy bar he had in his pocket"), S(U2, T2, "According to legend")], "medium"),
  C("c2", "The first food deliberately cooked was popcorn; the second was an egg, which exploded.", [S(U, T, "The first food deliberately cooked by Spencer was popcorn")]),
  C("c3", "Raytheon filed a patent application on October 8, 1945.", [S(U, T, "On October 8, 1945, Raytheon filed a United States patent application")]),
  C("c4", "In 1947 Raytheon's Radarange, the first commercial microwave oven, was almost 1.8 m tall and weighed 340 kg (750 lb).", [S(U, T, "It was almost 1.8 metres (5 ft 11 in) tall, and weighed 340 kilograms (750 lb).")])],
  "A Candy Bar Gave Us the Microwave", [
  L("l1", "A melted candy bar gave us the microwave oven.", ["melted"], ["c1"], 0.35),
  L("l2", "The story goes: in 1945, engineer Percy Spencer was working on radar at Raytheon.", ["radar"], ["c1"], 0.3),
  L("l3", "Standing near an active radar set, he noticed the candy bar in his pocket had melted.", ["melted."], ["c1"], 0.4),
  L("l4", "So he tried popcorn. It popped. Then an egg. It exploded in a co-worker's face.", ["exploded"], ["c2"], 0.4),
  L("l5", "Raytheon filed a patent that October.", ["patent"], ["c3"], 0.3),
  L("l6", "The first microwave oven went on sale in 1947. It was almost six feet tall, and weighed seven hundred and fifty pounds.", ["six"], ["c4"], 0.4)],
  "Microwave popcorn or stovetop? Pick a side.", ["side."], side("microwave", "MICROWAVE"), side("flame", "STOVETOP"), [
  sh("sh1", "l1", pxb(4686822, "a retro microwave in a kitchen", focusY=0.5)),
  sh("sh2", "l2", tw("Raytheon,", "1945", 10)),
  sh("sh3", "l2", icon("radar", "RADAR ENGINEER", "#20FFF6"), "radar"),
  sh("sh4", "l3", icon("candy", "A MELTED CANDY BAR", "#FF3B30")),
  sh("sh5", "l4", pxb(7603987, "freshly popped popcorn")),
  sh("sh5b", "l4", icon("egg", "THE EGG EXPLODED", "#FFD400"), "Then"),
  sh("sh6", "l5", tw("patent filed:", "Oct 8, 1945", 10)),
  sh("sh7", "l6", stat("750 lb", "the first microwave oven, 1947", "c4"))],
  "A Melted Candy Bar Gave Us the Microwave",
  "A melted candy bar gave us the microwave oven.\nThe story goes that in 1945, Raytheon engineer Percy Spencer noticed a candy bar in his pocket melting near an active radar set. He tried popcorn, which popped, then an egg, which exploded. The first microwave oven went on sale in 1947: almost six feet tall and 750 pounds.",
  ["microwave", "inventions", "science"], ["who invented the microwave", "microwave invented by accident", "Percy Spencer candy bar", "Radarange 1947", "microwave history"],
  "A melted candy bar gave us the microwave oven.", "Motion-graphics explainer on how the microwave oven was discovered.", [(U, T), (U2, T2)])

# 7 Play-Doh
U, T = W("Play-Doh")
video("playdoh-wallpaper.json", "Play-Doh was invented to clean wallpaper", "Play-Doh was first manufactured in Cincinnati as a wallpaper cleaner in the 1930s; Noah McVicker of Kutol Products made it at the request of Kroger to clean coal residue from wallpaper. After WWII demand shrank substantially, and vinyl wallpaper made such cleaners unnecessary. Nursery school teacher Kay Zufall, Joe McVicker's sister-in-law, saw children enjoy modelling it and persuaded the McVickers to make it a toy; she and her husband came up with the name Play-Doh. It was marketed as a toy from 1956. More than two billion cans were sold between 1955 and 2005.", "A cleaning product that became a toy.", [
  C("c1", "Play-Doh was first made in the 1930s as a wallpaper cleaner, by Noah McVicker at Kutol Products, to clean coal residue from wallpaper.", [S(U, T, "as a wallpaper cleaner in the 1930s")]),
  C("c2", "After World War II demand for wallpaper cleaning putty shrank substantially, and vinyl wallpaper made it unnecessary.", [S(U, T, "the demand for wallpaper cleaning putty shrank substantially")]),
  C("c3", "Nursery school teacher Kay Zufall saw children enjoy modelling it, persuaded the McVickers to sell it as a toy, and with her husband came up with the name Play-Doh.", [S(U, T, "came up with the name Play-Doh")]),
  C("c4", "It was sold as a toy from 1956; more than two billion cans were sold between 1955 and 2005.", [S(U, T, "More than two billion cans of Play-Doh were sold between 1955 and 2005.")])],
  "Play-Doh Was Made to Clean Walls", [
  L("l1", "Play-Doh was invented to clean wallpaper.", ["wallpaper."], ["c1"], 0.35),
  L("l2", "In the 1930s, Noah McVicker made a putty that wiped coal residue off wallpaper.", ["coal"], ["c1"], 0.3),
  L("l3", "But after World War Two, fewer homes needed it, and washable vinyl wallpaper arrived. Demand shrank.", ["shrank."], ["c2"], 0.4),
  L("l4", "Then a nursery school teacher, Kay Zufall, saw that her kids loved making things with it.", ["loved"], ["c3"], 0.3),
  L("l5", "She convinced the company to sell it as a toy, and helped name it Play-Doh.", ["Play-Doh."], ["c3"], 0.4),
  L("l6", "It hit the shelves in 1956. More than two billion cans sold in fifty years.", ["billion"], ["c4"], 0.4)],
  "Did you ever eat Play-Doh as a kid? Be honest.", ["honest."], {**YES, "label": "Guilty"}, {**NO, "label": "Never"}, [
  sh("sh1", "l1", pxb(12788655, "a child playing with modelling clay", focusY=0.45)),
  sh("sh2", "l1", pxb(33419833, "vintage patterned wallpaper"), "clean"),
  sh("sh3", "l2", tw("wallpaper cleaner:", "1930s", 10)),
  sh("sh4", "l3", icon("trending-down", "DEMAND SHRANK", "#FF3B30")),
  sh("sh5", "l4", pxb(8535614, "a girl modelling clay at a table", "Nursery school")),
  sh("sh6", "l5", pxb(8014324, "colourful bars of modelling clay")),
  sh("sh7", "l6", stat("2 billion", "cans sold, 1955–2005", "c4"))],
  "Play-Doh Was Invented to Clean Wallpaper",
  "Play-Doh was invented to clean wallpaper.\nIn the 1930s, Noah McVicker made a putty to wipe coal residue off wallpaper. After World War Two demand shrank. Then nursery teacher Kay Zufall saw kids loved making things with it, convinced the company to sell it as a toy, and helped name it Play-Doh. More than two billion cans sold in fifty years.",
  ["playdoh", "inventions", "toys"], ["play-doh invented to clean wallpaper", "play doh history", "Kay Zufall", "wallpaper cleaner toy", "who invented play-doh"],
  "Play-Doh was invented to clean wallpaper.", "Motion-graphics explainer on how Play-Doh started as wallpaper cleaner.", [(U, T)])

# 8 Treadmill
U, T = W("Treadmill"); U2, T2 = W("Penal_treadmill")
video("treadmill-prison.json", "The treadmill was invented as a punishment", "Treadmills for punishment were introduced in 1818 by English engineer Sir William Cubitt, to cure prisoners' idleness and produce useful work. Prisoners walked in silence for six hours a day, effectively climbing 5,000 to 14,000 vertical feet. Treadwheels were abolished in Britain in 1902. The first American patent for a treadmill 'training machine' was issued on June 17, 1913.", "From punishment to gym membership.", [
  C("c1", "Treadmills for punishment were introduced in 1818 by English engineer William Cubitt, to cure prisoners' idleness.", [S(U, T, "Treadmills for punishment were introduced in 1818 by an English engineer named Sir William Cubitt")]),
  C("c2", "Prisoners walked in silence for six hours a day.", [S(U2, T2, "They walked in silence for six hours a day")]),
  C("c3", "That was effectively climbing 5,000 to 14,000 vertical feet.", [S(U, T, "effectively climbing 5,000 to 14,000 vertical feet")]),
  C("c4", "Treadwheels were abolished in Britain in 1902.", [S(U2, T2, "The use of treadwheels was abolished in Britain in 1902")], "medium"),
  C("c5", "The first American patent for a treadmill 'training machine' was issued on June 17, 1913.", [S(U, T, "was issued on June 17, 1913")])],
  "The Treadmill Was a Punishment", [
  L("l1", "The treadmill was invented as a punishment for prisoners.", ["punishment"], ["c1"], 0.35),
  L("l2", "In 1818, English engineer William Cubitt built a giant wheel with steps, to cure prisoners of idleness.", ["idleness."], ["c1"], 0.3),
  L("l3", "Prisoners walked it for six hours a day. In silence.", ["silence."], ["c2"], 0.4),
  L("l4", "That's like climbing up to fourteen thousand feet. Every day.", ["fourteen"], ["c3"], 0.4),
  L("l5", "Britain only abolished it in 1902.", ["1902."], ["c4"], 0.3),
  L("l6", "And in 1913, the first American patent turned it into a training machine.", ["training"], ["c5"], 0.4)],
  "Treadmill or running outside? Pick one.", ["one."], side("dumbbell", "TREADMILL"), side("trees", "OUTSIDE"), [
  sh("sh1", "l1", pxb(30704307, "a man running on a treadmill", focusY=0.45)),
  sh("sh2", "l1", icon("lock", "MADE FOR PRISONERS", "#FF3B30"), "punishment"),
  sh("sh3", "l2", tw("William Cubitt,", "1818", 10)),
  sh("sh4", "l2", icon("cog", "A GIANT WHEEL OF STEPS", "#FFD400"), "giant"),
  sh("sh5", "l3", stat("6 hrs", "a day on the wheel, in silence", "c2")),
  sh("sh6", "l4", stat("14,000 ft", "climbed, on a long day", "c3")),
  sh("sh7", "l5", tw("abolished in Britain:", "1902", 10)),
  sh("sh8", "l6", pxb(5411023, "a row of treadmills facing a window", "Patent, 1913"))],
  "The Treadmill Was Invented to Punish Prisoners",
  "The treadmill was invented as a punishment for prisoners.\nIn 1818, English engineer William Cubitt built a giant stepped wheel to cure prisoners of idleness. They walked it six hours a day, in silence, climbing up to 14,000 feet. Britain abolished it in 1902, and in 1913 the first American patent turned it into a training machine.",
  ["treadmill", "history", "fitness"], ["treadmill invented for prisoners", "treadmill history", "penal treadmill", "William Cubitt treadwheel", "treadmill punishment"],
  "The treadmill was invented as a punishment for prisoners.", "Motion-graphics explainer on the treadmill's origin as a prison punishment.", [(U, T), (U2, T2)])

# 9 Listerine
U, T = W("Listerine")
video("listerine-floor-cleaner.json", "Listerine was once sold as a floor cleaner", "Listerine was developed in 1879 by Joseph Lawrence in St. Louis as a surgical antiseptic and named after Joseph Lister. It was sold, in distilled form, as both a floor cleaner and a cure for gonorrhea. It was promoted to dentists in 1895 and became the first over-the-counter mouthwash in the US in 1914. It became a success in the 1920s when pitched as a solution for chronic halitosis.", "A surgical antiseptic that sold the fear of bad breath.", [
  C("c1", "Listerine was developed in 1879 by Joseph Lawrence as a surgical antiseptic, named in honor of Joseph Lister.", [S(U, T, "Listerine was developed in 1879 by Joseph Lawrence")]),
  C("c2", "It was sold, in distilled form, as both a floor cleaner and a cure for gonorrhea.", [S(U, T, "both a floor cleaner and a cure for gonorrhea")]),
  C("c3", "It was promoted to dentists in 1895 and became the first over-the-counter mouthwash sold in the US in 1914.", [S(U, T, "the first over-the-counter mouthwash sold in the United States, in 1914")]),
  C("c4", "It became a success in the 1920s when pitched as a solution for 'chronic halitosis'.", [S(U, T, "chronic halitosis")])],
  "Listerine Was Sold as Floor Cleaner", [
  L("l1", "Listerine was once sold as a floor cleaner.", ["floor"], ["c2"], 0.35),
  L("l2", "In 1879, chemist Joseph Lawrence made it as a surgical antiseptic, named after the surgeon Joseph Lister.", ["Lister."], ["c1"], 0.3),
  L("l3", "It was also sold as a floor cleaner. And as a cure for gonorrhea.", ["gonorrhea."], ["c2"], 0.4),
  L("l4", "Dentists got it in 1895. And in 1914, it became America's first mouthwash sold over the counter.", ["mouthwash"], ["c3"], 0.3),
  L("l5", "But it only took off in the 1920s, when the ads warned about chronic halitosis.", ["halitosis."], ["c4"], 0.4),
  L("l6", "It didn't just sell mouthwash. It sold the fear of bad breath.", ["fear"], ["c4"], 0.4)],
  "Mouthwash every day, or never? Pick one.", ["one."], side("calendar-check", "EVERY DAY"), side("x", "NEVER"), [
  sh("sh1", "l1", pxb(8279511, "a woman holding a glass of blue liquid", focusY=0.4)),
  sh("sh2", "l1", icon("spray-can", "A FLOOR CLEANER", "#FFD400"), "floor"),
  sh("sh3", "l2", tw("surgical antiseptic:", "1879", 10)),
  sh("sh4", "l2", pxb(14837988, "antique apothecary bottles", "Named after Joseph Lister"), "named"),
  sh("sh5", "l3", icon("biohazard", "A GONORRHEA CURE?", "#FF3B30")),
  sh("sh6", "l4", tw("first over-the-counter mouthwash:", "1914", 10)),
  sh("sh7", "l5", pxb(7623584, "a hand reaching for a glass in a bathroom", "1920s ads: halitosis")),
  sh("sh8", "l6", icon("wind", "THE FEAR OF BAD BREATH", "#20FFF6"))],
  "Listerine Was Once Sold as a Floor Cleaner",
  "Listerine was once sold as a floor cleaner.\nJoseph Lawrence made it in 1879 as a surgical antiseptic, named after Joseph Lister. It was also sold as a floor cleaner and a cure for gonorrhea. In 1914 it became America's first over-the-counter mouthwash, but it only took off in the 1920s, when ads warned about \"chronic halitosis\".",
  ["listerine", "marketing", "history"], ["listerine floor cleaner", "listerine history", "chronic halitosis ads", "Joseph Lister Listerine", "first mouthwash"],
  "Listerine was once sold as a floor cleaner.", "Motion-graphics explainer on Listerine's surprising early uses.", [(U, T)])

# 10 Slinky
U, T = W("Slinky")
video("slinky-shelf.json", "The Slinky started with a falling spring", "The Slinky was invented and developed by naval engineer Richard T. James in 1943, after he saw a spring 'stepping' downward after being knocked off a shelf. He thought that with the right steel and tension he could make it walk. It was demonstrated at Gimbels in Philadelphia on November 27, 1945, at $1 each; the first 400 sold in 90 minutes. About 300 million were sold in its first 60 years.", "An accident that walks downstairs.", [
  C("c1", "In 1943 naval engineer Richard James saw a spring 'stepping' downward after being knocked off a shelf.", [S(U, T, "observed a spring 'stepping' downward after being knocked off a shelf")]),
  C("c2", "He thought with the right property of steel and tension, he could make it walk.", [S(U, T, "I could make it walk")]),
  C("c3", "It was demonstrated at Gimbels in Philadelphia in November 1945 at $1 each; the first 400 sold in 90 minutes.", [S(U, T, "the first 400 units were sold in 90 minutes")]),
  C("c4", "About 300 million Slinkys were sold in its first 60 years.", [S(U, T, "In its first 60 years, about 300 million Slinkys were sold.")])],
  "The Slinky Fell Off a Shelf", [
  L("l1", "The Slinky started with a spring falling off a shelf.", ["falling"], ["c1"], 0.35),
  L("l2", "In 1943, naval engineer Richard James knocked a spring off a shelf, and watched it step its way down.", ["step"], ["c1"], 0.3),
  L("l3", "He thought: with the right steel and the right tension, I could make it walk.", ["walk."], ["c2"], 0.4),
  L("l4", "In November 1945, he showed it off at Gimbels department store in Philadelphia. One dollar each.", ["dollar"], ["c3"], 0.3),
  L("l5", "The first four hundred sold in ninety minutes.", ["ninety"], ["c3"], 0.4),
  L("l6", "In its first sixty years, about three hundred million were sold.", ["million"], ["c4"], 0.4)],
  "Did your Slinky ever make it down the stairs? Yes or no.", ["no."], YES, NO, [
  sh("sh1", "l1", pxb(7123078, "a hand holding a pink slinky", focusY=0.5)),
  sh("sh2", "l2", tw("naval engineer,", "1943", 10)),
  sh("sh3", "l2", pxb(7123081, "close-up of coiled slinky toys"), "knocked"),
  sh("sh4", "l3", icon("footprints", "MAKE IT WALK", "#20FFF6")),
  sh("sh5", "l4", tw("Philadelphia, 1945:", "$1", 10)),
  sh("sh6", "l5", stat("400", "sold in 90 minutes", "c3")),
  sh("sh7", "l6", pxb(7123048, "pastel slinky toys standing up", "300 million sold"))],
  "The Slinky Was Invented When a Spring Fell Off a Shelf",
  "The Slinky started with a spring falling off a shelf.\nIn 1943, naval engineer Richard James knocked a spring off a shelf and watched it step its way down. He thought he could make it walk. In November 1945 he showed it at Gimbels in Philadelphia for a dollar each, and the first 400 sold in 90 minutes.",
  ["slinky", "toys", "inventions"], ["slinky invented by accident", "slinky history", "Richard James slinky", "Gimbels 1945 slinky", "who invented the slinky"],
  "The Slinky started with a spring falling off a shelf.", "Motion-graphics explainer on how the Slinky was invented.", [(U, T)])

# 11 Burrito
U, T = W("Sandwich")
video("burrito-not-sandwich.json", "A court ruled a burrito is not a sandwich", "In 2006 a Massachusetts court considered whether a burrito restaurant breached another restaurant's lease clause banning other 'sandwich' shops. It ruled that a sandwich includes at least two slices of bread and that 'sandwich' is not commonly understood to include burritos, tacos and quesadillas. In 2024 an Indiana court ruled that tacos and burritos are 'Mexican-style sandwiches'.", "Two courts, two answers.", [
  C("c1", "In 2006, a Massachusetts court ruled on a lease clause banning other 'sandwich' shops when a restaurant selling burritos wanted to move in.", [S(U, T, "a no-compete clause in its lease prohibiting other")]),
  C("c2", "The 2006 Massachusetts court ruled that a sandwich includes at least two slices of bread.", [S(U, T, "a sandwich includes at least two slices of bread")]),
  C("c3", "The court found 'sandwich' is not commonly understood to include burritos, tacos, and quesadillas.", [S(U, T, "is not commonly understood to include burritos, tacos, and quesadillas")]),
  C("c4", "In 2024 an Indiana court ruled that tacos and burritos are Mexican-style sandwiches.", [S(U, T, "tacos and burritos are Mexican-style sandwiches")])],
  "A Court Ruled Burritos Aren't Sandwiches", [
  L("l1", "A court ruled that a burrito is not a sandwich.", ["not"], ["c3"], 0.35),
  L("l2", "In 2006, a restaurant in a Massachusetts shopping centre had a lease that banned other sandwich shops.", ["sandwich"], ["c1"], 0.3),
  L("l3", "Then a burrito place wanted to move in. So, was it a sandwich shop?", ["sandwich"], ["c1"], 0.4),
  L("l4", "The court said a sandwich needs at least two slices of bread.", ["two"], ["c2"], 0.3),
  L("l5", "Burritos, tacos and quesadillas? Not sandwiches.", ["Not"], ["c3"], 0.4),
  L("l6", "But in 2024, a court in Indiana ruled that tacos and burritos are Mexican-style sandwiches.", ["Mexican-style"], ["c4"], 0.4)],
  "Is a burrito a sandwich? Yes or no.", ["no."], YES, NO, [
  sh("sh1", "l1", pxb(18330007, "a hand holding a grilled burrito", focusY=0.45)),
  sh("sh2", "l1", icon("gavel", "NOT A SANDWICH", "#FF3B30"), "not"),
  sh("sh3", "l2", tw("Massachusetts,", "2006", 10)),
  sh("sh4", "l2", icon("file-text", "NO OTHER SANDWICH SHOPS", "#FFD400"), "lease"),
  sh("sh5", "l3", pxb(18330013, "a grilled burrito in paper")),
  sh("sh6", "l4", pxb(19202817, "a club sandwich", "Two slices of bread")),
  sh("sh7", "l5", versus(side("sandwich", "SANDWICH", "Two slices"), side("x", "BURRITO", "Not a sandwich"), "none")),
  sh("sh8", "l6", tw("Indiana, 2024:", "Mexican-style sandwiches", 14))],
  "A Court Ruled a Burrito Is Not a Sandwich",
  "A court ruled that a burrito is not a sandwich.\nIn 2006, a Massachusetts restaurant's lease banned other sandwich shops, and then a burrito place wanted to move in. The court said a sandwich needs at least two slices of bread, so burritos, tacos and quesadillas aren't sandwiches. But in 2024, an Indiana court called tacos and burritos \"Mexican-style sandwiches\".",
  ["burrito", "sandwich", "debate"], ["is a burrito a sandwich", "burrito sandwich court case", "2006 burrito ruling", "Mexican-style sandwich Indiana", "what counts as a sandwich"],
  "A court ruled that a burrito is not a sandwich.", "Motion-graphics explainer on the court cases over whether a burrito is a sandwich.", [(U, T)])
