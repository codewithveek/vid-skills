import os
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, "mk.py")).read())
exec(open(os.path.join(_d, "batchlib.py")).read())

# 5 Fortune cookies
U, T = W("Fortune_cookie")
video("fortune-cookie-japanese.json", "Fortune cookies are probably Japanese, not Chinese", "Fortune cookies most likely originated from cookies made by Japanese immigrants to the United States; the exact origin is unclear. A Japanese cookie called tsujiura senbei had a fortune slip wedged into its bend. Makoto Hagiwara of San Francisco's Japanese Tea Garden is reported to have served them first in the US in the early 1900s; David Jung of Los Angeles claimed to have invented them in 1918. One theory is that Japanese American internment in WWII gave Chinese manufacturers the opportunity to take them over. In 1983 San Francisco's Court of Historical Review ruled in favour of San Francisco. In 1992 Wonton Food tried to expand into China but gave up after fortune cookies were considered 'too American'.", "A Chinese-restaurant classic with a Japanese past.", [
  C("c1", "Fortune cookies most likely originated from cookies made by Japanese immigrants to the United States; the exact origin is unclear.", [S(U, T, "They most likely originated from cookies made by Japanese immigrants")]),
  C("c2", "A Japanese cookie called tsujiura senbei had the fortune slip wedged into the bend of the cookie.", [S(U, T, "This kind of cookie is called tsujiura senbei")]),
  C("c3", "Makoto Hagiwara of San Francisco's Japanese Tea Garden is reported to have been the first in the US to serve them; David Jung of Los Angeles claimed he invented them in 1918.", [S(U, T, "made a competing claim that he invented the cookie in 1918")]),
  C("c4", "One theory is that Japanese American internment during WWII gave Chinese manufacturers the opportunity to take over.", [S(U, T, "This gave an opportunity for Chinese manufacturers")], "medium"),
  C("c5", "In 1983, San Francisco's Court of Historical Review ruled in favour of San Francisco.", [S(U, T, "Court of Historical Review attempted to settle the dispute in 1983")]),
  C("c6", "In 1992 Wonton Food tried to expand into China but gave up after fortune cookies were considered 'too American'.", [S(U, T, "too American")])],
  "Fortune Cookies Are Probably Japanese", [
  L("l1", "Fortune cookies probably aren't Chinese. They're most likely Japanese.", ["Japanese."], ["c1"], 0.35),
  L("l2", "In Japan, there's an old cookie called tsujiura senbei, with a paper fortune tucked into its fold.", ["fortune"], ["c2"], 0.3),
  L("l3", "In America, the first to serve them was reportedly Makoto Hagiwara, at San Francisco's Japanese Tea Garden.", ["Hagiwara,"], ["c3"], 0.3),
  L("l4", "One theory: during World War Two, Japanese Americans were sent to internment camps, and Chinese bakeries took over.", ["Chinese"], ["c4"], 0.4),
  L("l5", "In 1983, a San Francisco court even held a hearing on who invented them. San Francisco won.", ["won."], ["c5"], 0.3),
  L("l6", "And when a company tried selling them in China, it gave up. They were too American.", ["American."], ["c6"], 0.4)],
  "Do you actually eat the cookie, or just read the fortune?", ["fortune?"], side("cookie", "EAT IT"), side("scroll-text", "JUST READ"), [
  sh("sh1", "l1", pxb(12585772, "a fortune cookie with a paper message", focusY=0.5)),
  sh("sh2", "l1", versus(side("x", "CHINESE?", "Probably not"), side("check", "JAPANESE", "Most likely"), "right"), "Japanese."),
  sh("sh3", "l2", tw("Japan:", "tsujiura senbei", 12)),
  sh("sh4", "l3", pxb(11463220, "a single fortune cookie", "San Francisco's Japanese Tea Garden")),
  sh("sh5", "l4", icon("factory", "CHINESE BAKERIES TOOK OVER", "#FFD400")),
  sh("sh6", "l5", tw("San Francisco hearing:", "1983", 10)),
  sh("sh7", "l6", pxb(6691850, "hands opening a fortune cookie", "\"Too American\""))],
  "Fortune Cookies Are Probably Japanese, Not Chinese",
  "Fortune cookies probably aren't Chinese. They're most likely Japanese.\nJapan has an old cookie called tsujiura senbei, with a paper fortune tucked into its fold, and Makoto Hagiwara of San Francisco's Japanese Tea Garden was reportedly the first to serve them in America. One theory says Chinese bakeries took over during World War Two. When a company tried selling them in China, they were \"too American\".",
  ["fortunecookie", "foodhistory", "mythbusting"], ["fortune cookies Japanese origin", "are fortune cookies Chinese", "tsujiura senbei", "Makoto Hagiwara", "fortune cookie history"],
  "Fortune cookies probably aren't Chinese. They're most likely Japanese.", "Motion-graphics explainer on the likely Japanese origin of fortune cookies.", [(U, T)])

# 6 Tea bag
U, T = W("Tea_bag")
video("tea-bag-myth.json", "The tea bag wasn't invented by accident", "A popular legend says New York tea importer Thomas Sullivan shipped tea in silk bags around 1908 and customers brewed them whole by mistake. Sullivan did successfully market silk tea bags in about 1908. But Roberta Lawson and Mary McLaren of Milwaukee had filed a patent for a 'Tea Leaf Holder' in 1901, granted in 1903 (US patent 723287).", "Two women from Milwaukee beat the legend by seven years.", [
  C("c1", "A popular legend says customers of New York tea importer Thomas Sullivan brewed his silk tea bags whole by mistake.", [S(U, T, "A popular legend")]),
  C("c2", "Tea bags were successfully marketed in about 1908 by Thomas Sullivan, a tea and coffee importer from New York.", [S(U, T, "successfully marketed in about 1908 by Thomas Sullivan")]),
  C("c3", "Roberta Lawson and Mary McLaren of Milwaukee were granted US patent 723287 for a Tea Leaf Holder, which they filed in 1901.", [S(U, T, "Roberta Lawson and Mary McLaren, of Milwaukee, Wisconsin")])],
  "The Tea Bag Wasn't an Accident", [
  L("l1", "You've probably heard the tea bag was invented by accident. It wasn't.", ["wasn't."], ["c1"], 0.35),
  L("l2", "The legend says that around 1908, a New York tea merchant, Thomas Sullivan, sent out tea in little silk bags.", ["silk"], ["c1", "c2"], 0.3),
  L("l3", "His customers didn't open them. They dunked the whole bag in the water. And the tea bag was born.", ["whole"], ["c1"], 0.4),
  L("l4", "Sullivan really did sell silk tea bags. But he wasn't first.", ["first."], ["c2"], 0.3),
  L("l5", "In 1901, two women from Milwaukee, Roberta Lawson and Mary McLaren, filed a patent for a tea leaf holder.", ["patent"], ["c3"], 0.4),
  L("l6", "Seven years before the accident that supposedly started it all.", ["Seven"], ["c3"], 0.4)],
  "Tea bags or loose leaf? Pick a side.", ["side."], side("coffee", "TEA BAGS"), side("leaf", "LOOSE LEAF"), [
  sh("sh1", "l1", pxb(34938953, "a tea bag brewing in a glass cup", focusY=0.5)),
  sh("sh2", "l1", icon("x", "NOT AN ACCIDENT", "#FF3B30"), "invented"),
  sh("sh3", "l2", tw("New York, around", "1908", 10)),
  sh("sh4", "l3", pxb(34956431, "a tea bag in a glass of red tea", "Dunked by mistake?")),
  sh("sh5", "l4", icon("badge-check", "REAL, BUT NOT FIRST", "#FFD400")),
  sh("sh6", "l5", tw("Milwaukee patent:", "1901", 10)),
  sh("sh6b", "l5", icon("file-text", "A TEA LEAF HOLDER", "#20FFF6"), "filed"),
  sh("sh7", "l6", stat("7 yrs", "before the legend", "c3"))],
  "The Tea Bag Wasn't Invented by Accident",
  "You've probably heard the tea bag was invented by accident. It wasn't.\nThe legend says New York merchant Thomas Sullivan sent out tea in silk bags around 1908, and customers dunked them whole. Sullivan did sell silk tea bags, but in 1901 two women from Milwaukee, Roberta Lawson and Mary McLaren, had already filed a patent for a tea leaf holder.",
  ["teabag", "tea", "mythbusting"], ["tea bag invented by accident", "who invented the tea bag", "Thomas Sullivan tea bag", "Roberta Lawson Mary McLaren", "tea bag patent 1901"],
  "You've probably heard the tea bag was invented by accident. It wasn't.", "Motion-graphics explainer on the real origin of the tea bag.", [(U, T)])

# 7 Chewing gum
U, T = W("Chewing_gum"); U2, T2 = W("American_Chicle_Company")
video("chewing-gum-tires.json", "Chewing gum came from a failed attempt to make tires", "Chicle was brought from Mexico by former president Antonio López de Santa Anna to New York, where he gave it to Thomas Adams for use as a rubber substitute. Adams first tried to make it into a rubber suitable for tires; when that didn't work, he turned it into chewing gum. It was marketed as Adams New York Chewing Gum in 1871, the year Adams patented the first chewing gum making machine. Black Jack licorice gum followed.", "A failed rubber that became a habit.", [
  C("c1", "Former Mexican president Antonio López de Santa Anna brought chicle to New York and gave it to Thomas Adams for use as a rubber substitute.", [S(U, T, "for use as a rubber substitute")]),
  C("c2", "Adams first tried to make it into a rubber suitable for making tires; when that didn't work, he turned it into chewing gum.", [S(U2, T2, "When that didn't work, he turned the chicle into a chewing gum.")]),
  C("c3", "It was marketed as Adams New York Chewing Gum in 1871; that year Adams patented the first chewing gum making machine.", [S(U, T, "marketed as Adams New York Chewing Gum in 1871"), S(U2, T2, "In 1871, Adams patented the first chewing gum making machine.")]),
  C("c4", "Adams created Black Jack, a licorice-flavoured gum.", [S(U, T, "Black Jack (1884), which is flavored with licorice")])],
  "Chewing Gum Was Supposed to Be Tires", [
  L("l1", "Chewing gum started as a failed attempt to make tires.", ["tires."], ["c2"], 0.35),
  L("l2", "Antonio López de Santa Anna, the former president of Mexico, brought a tree sap called chicle to New York.", ["chicle"], ["c1"], 0.3),
  L("l3", "He gave it to inventor Thomas Adams, as a cheap substitute for rubber.", ["rubber."], ["c1"], 0.3),
  L("l4", "Adams tried to turn it into rubber for tires. It didn't work.", ["didn't"], ["c2"], 0.4),
  L("l5", "So he made something people could chew instead. In 1871 he sold it as Adams New York Chewing Gum, and patented a machine to make it.", ["chew"], ["c3"], 0.3),
  L("l6", "Later came Black Jack, flavoured with licorice.", ["licorice."], ["c4"], 0.4)],
  "Do you swallow your gum, or always spit it out? Be honest.", ["honest."], side("check", "SWALLOW"), side("x", "SPIT"), [
  sh("sh1", "l1", pxb(6604416, "a woman blowing a pink bubble gum bubble", focusY=0.45)),
  sh("sh2", "l1", icon("circle-dot", "MEANT FOR TIRES", "#FF3B30"), "failed"),
  sh("sh3", "l2", icon("trees", "CHICLE: A TREE SAP", "#20FFF6")),
  sh("sh4", "l3", tw("Thomas Adams:", "a rubber substitute?", 12)),
  sh("sh5", "l4", icon("x", "TIRES: FAILED", "#FF3B30")),
  sh("sh6", "l5", tw("on sale:", "1871", 10)),
  sh("sh7", "l5", pxb(28558343, "a woman blowing a bubble gum bubble", "Adams New York Chewing Gum"), "patented"),
  sh("sh8", "l6", icon("candy", "BLACK JACK: LICORICE", "#FFD400"))],
  "Chewing Gum Started as a Failed Attempt at Tires",
  "Chewing gum started as a failed attempt to make tires.\nFormer Mexican president Antonio López de Santa Anna brought a tree sap called chicle to New York and gave it to Thomas Adams as a cheap substitute for rubber. Adams couldn't make it into tires, so he sold it as chewing gum in 1871, and patented a machine to make it.",
  ["chewinggum", "inventions", "history"], ["chewing gum history", "Thomas Adams chewing gum", "chicle rubber substitute", "Santa Anna chewing gum", "who invented chewing gum"],
  "Chewing gum started as a failed attempt to make tires.", "Motion-graphics explainer on how chewing gum came from a failed rubber experiment.", [(U, T), (U2, T2)])

# 8 Ice cream cone
U, T = W("Ice_cream_cone")
video("ice-cream-cone-myth.json", "The ice cream cone wasn't invented at the 1904 World's Fair", "A popular story says that at the 1904 St. Louis World's Fair an ice cream vendor ran out of paper cups and Ernest Hamwi curled a waffle cookie into a cone; this is much disputed and others, such as the Doumar family, also claim credit. Edible cones were mentioned in French cookbooks as early as 1825; the earliest certain evidence is Mrs A. B. Marshall's Book of Cookery (1888), with a 'Cornet with Cream' recipe. Italo Marchiony of New York received a patent for a cone mould in December 1903.", "The fair made it famous. It didn't make it.", [
  C("c1", "A popular story says at the 1904 World's Fair an ice cream vendor ran out of paper cups and Ernest Hamwi curled a waffle cookie into a receptacle; it is much disputed.", [S(U, T, "an ice cream vendor ran out of paper cups")]),
  C("c2", "Edible cones were mentioned in French cooking books as early as 1825.", [S(U, T, "edible cones were mentioned in French cooking books as early as 1825")]),
  C("c3", "The earliest certain evidence of ice cream cones comes from Mrs A. B. Marshall's Book of Cookery (1888).", [S(U, T, "The earliest certain evidence of ice cream cones come from Mrs A. B. Marshall's Book of Cookery (1888)")]),
  C("c4", "Italo Marchiony of New York was issued a patent for a cone mould on 15 December 1903.", [S(U, T, "issued 15 December 1903")])],
  "The Cone Wasn't Born at the Fair", [
  L("l1", "The ice cream cone wasn't invented at the 1904 World's Fair.", ["wasn't"], ["c1"], 0.35),
  L("l2", "The story goes: an ice cream seller in St. Louis ran out of cups, and the waffle seller next to him rolled a waffle into a cone.", ["cone."], ["c1"], 0.3),
  L("l3", "It's a great story. But even the claim is disputed. Several people say it was them.", ["disputed."], ["c1"], 0.4),
  L("l4", "And cones are older. French cookbooks mentioned edible cones as early as 1825.", ["1825."], ["c2"], 0.3),
  L("l5", "In 1888, an English cookbook by Agnes Marshall printed a recipe for a cornet with cream.", ["cornet"], ["c3"], 0.3),
  L("l6", "And a New Yorker, Italo Marchiony, patented a mould for cones in 1903. A year before the fair.", ["year"], ["c4"], 0.4)],
  "Cone or cup? Pick one.", ["one."], side("ice-cream-cone", "CONE"), side("cup-soda", "CUP"), [
  sh("sh1", "l1", pxb(38987559, "a vanilla ice cream cone on a dark background", focusY=0.5)),
  sh("sh2", "l1", tw("St. Louis World's Fair:", "1904", 10), "World's"),
  sh("sh3", "l2", pxb(19664626, "a stack of golden waffles", "The waffle seller next door")),
  sh("sh4", "l3", icon("users", "SEVERAL CLAIMANTS", "#FFD400")),
  sh("sh5", "l4", tw("French cookbooks:", "1825", 10)),
  sh("sh6", "l5", pxb(7761650, "a hand holding an ice cream cone", "Cornet with cream, 1888")),
  sh("sh7", "l6", tw("cone mould patent:", "1903", 10)),
  sh("sh7b", "l6", stat("1 yr", "before the fair", "c4"), "year")],
  "The Ice Cream Cone Wasn't Invented at the World's Fair",
  "The ice cream cone wasn't invented at the 1904 World's Fair.\nThe story says a St. Louis ice cream seller ran out of cups and the waffle seller next door rolled a waffle into a cone, but even that claim is disputed. French cookbooks mentioned edible cones by 1825, Agnes Marshall printed a cornet recipe in 1888, and Italo Marchiony patented a cone mould in 1903.",
  ["icecream", "foodhistory", "mythbusting"], ["who invented the ice cream cone", "ice cream cone 1904 world's fair", "Italo Marchiony", "Agnes Marshall cornet", "ice cream cone myth"],
  "The ice cream cone wasn't invented at the 1904 World's Fair.", "Motion-graphics explainer on the real history of the ice cream cone.", [(U, T)])

# 9 Champagne
U, T = W("Dom_P%C3%A9rignon_(monk)"); T = "Dom Pérignon (monk) - Wikipedia"; U2, T2 = W("Champagne")
video("champagne-dom-perignon.json", "The monk credited with champagne tried to stop the bubbles", "Dom Pérignon (1638-1715), a Benedictine monk and cellarer at the Abbey of Hautvillers from 1668, is erroneously credited with inventing sparkling champagne. Refermentation was a problem that could make bottles explode; he tried to avoid it. Bubbles were considered a fault, and the pressure led sparkling wine to be called the devil's wine. The quote 'Come quickly, I am tasting the stars!' first appears to have been in a late-19th-century print advertisement. Christopher Merret documented adding sugar to create a second fermentation in a 1662 paper to the Royal Society, six years before Pérignon arrived at Hautvillers.", "The man on the label fought the bubbles.", [
  C("c1", "Popular tales frequently, but erroneously, credit Dom Pérignon with the invention of sparkling champagne.", [S(U, T, "Popular tales frequently, but erroneously, credit him with the invention of sparkling champagne.")]),
  C("c2", "Refermentation could make bottles explode, and Dom Pérignon tried to avoid it.", [S(U, T, "Dom Pérignon thus tried to avoid refermentation.")]),
  C("c3", "Bubbles were then considered a fault; exploding bottles led it to be called the devil's wine.", [S(U2, T2, "At the time, bubbles were considered a fault.")]),
  C("c4", "The quote 'Come quickly, I am tasting the stars!' first appears to have been in a late-19th-century print advertisement.", [S(U, T, "appears to have been in a print advertisement in the late 19th century")]),
  C("c5", "Christopher Merret documented adding sugar to wine for a second fermentation in a 1662 paper to the Royal Society, six years before Dom Pérignon arrived at Hautvillers.", [S(U2, T2, "six years before Dom Pérignon set foot in the Abbey of Hautvillers")])],
  "He Tried to Get Rid of the Bubbles", [
  L("l1", "The monk famous for inventing champagne actually tried to get rid of the bubbles.", ["rid"], ["c2"], 0.35),
  L("l2", "Dom Pérignon was the cellar master at a French abbey from 1668.", ["abbey"], ["c1"], 0.3),
  L("l3", "Back then, bubbles were a fault. They could make bottles explode. People called it the devil's wine.", ["devil's"], ["c3"], 0.4),
  L("l4", "So Dom Pérignon worked to stop the wine from fermenting again in the bottle.", ["stop"], ["c2"], 0.3),
  L("l5", "His famous line, Come quickly, I am tasting the stars? It seems to come from an advert, two hundred years later.", ["advert,"], ["c4"], 0.4),
  L("l6", "And the recipe for adding bubbles on purpose? An Englishman, Christopher Merret, wrote it up in 1662.", ["Englishman,"], ["c5"], 0.4)],
  "Champagne at New Year's: yes or overrated?", ["overrated?"], side("wine", "YES"), side("x", "OVERRATED"), [
  sh("sh1", "l1", pxb(7615249, "a champagne bottle popping with spray", focusY=0.5)),
  sh("sh2", "l1", icon("ban", "NO BUBBLES, PLEASE", "#FF3B30"), "tried"),
  sh("sh3", "l2", tw("Hautvillers Abbey,", "1668", 10)),
  sh("sh4", "l3", pxb(19714324, "rows of wine bottles in a cellar", "Bubbles were a fault")),
  sh("sh5", "l3", icon("bomb", "EXPLODING BOTTLES", "#FF3B30"), "explode."),
  sh("sh6", "l4", pxb(38598629, "a champagne bottle overflowing")),
  sh("sh7", "l5", tw("\"I am tasting the stars\":", "an advert", 12)),
  sh("sh8", "l6", tw("Christopher Merret,", "1662", 10))],
  "The Monk Credited With Champagne Tried to Stop the Bubbles",
  "The monk famous for inventing champagne actually tried to get rid of the bubbles.\nWhen Dom Pérignon ran the cellar at Hautvillers Abbey from 1668, bubbles were a fault that could make bottles explode, and he worked to stop the wine fermenting again. His famous \"tasting the stars\" line seems to come from a 19th-century advert. An Englishman, Christopher Merret, described adding bubbles on purpose in 1662.",
  ["champagne", "wine", "mythbusting"], ["did Dom Perignon invent champagne", "Dom Perignon bubbles", "tasting the stars quote", "Christopher Merret 1662", "champagne history"],
  "The monk famous for inventing champagne actually tried to get rid of the bubbles.", "Motion-graphics explainer on Dom Pérignon and the real history of champagne bubbles.", [(U, T), (U2, T2)])

# 10 Pez
U, T = W("Pez")
video("pez-for-smokers.json", "Pez was sold to adults as an alternative to smoking", "PEZ was first marketed as a compressed peppermint sweet in Vienna in 1927 by Eduard Haas III. The name abbreviates the German PfeffErminZ (peppermint). The first dispensers, introduced at the 1949 Vienna Trade Fair and shaped like a cigarette lighter, dispensed an adult breath mint marketed as an alternative to tobacco. In 1952 Haas brought it to the US, and in 1955 the company put heads on the dispensers and marketed them to children.", "A grown-up's mint turned kid's toy.", [
  C("c1", "PEZ was first marketed as a compressed peppermint sweet in Vienna in 1927 by Eduard Haas III.", [S(U, T, "first marketed as a compressed peppermint sweet in Vienna, Austria, in 1927")]),
  C("c2", "The name is an abbreviation of PfeffErminZ, German for peppermint.", [S(U, T, "PfeffErminZ")]),
  C("c3", "The first dispensers, shaped like a cigarette lighter, dispensed an adult breath mint marketed as an alternative to tobacco; the first dispenser was introduced in 1949.", [S(U, T, "marketed as an alternative to tobacco")]),
  C("c4", "In 1952 Haas introduced it to the United States; in 1955 the company put heads on the dispensers and marketed them for children.", [S(U, T, "placed heads on the dispensers and marketed them for children")])],
  "Pez Was Made for Smokers", [
  L("l1", "Pez wasn't made for kids. It was sold to adults as an alternative to smoking.", ["smoking."], ["c3"], 0.35),
  L("l2", "In 1927, in Vienna, Eduard Haas created a pressed peppermint candy.", ["peppermint"], ["c1"], 0.3),
  L("l3", "The name? Take the German word for peppermint, Pfefferminz. First letter, middle letter, last letter. P, E, Z.", ["P,"], ["c2"], 0.4),
  L("l4", "In 1949 came the dispenser. It was shaped like a cigarette lighter, and sold as a breath mint instead of tobacco.", ["lighter,"], ["c3"], 0.3),
  L("l5", "Then Pez came to America in 1952.", ["America"], ["c4"], 0.3),
  L("l6", "And in 1955, the company stuck cartoon heads on the dispensers, and sold them to children.", ["children."], ["c4"], 0.4)],
  "Did you ever have a Pez dispenser? Yes or no.", ["no."], YES, NO, [
  sh("sh1", "l1", pxb(4016656, "striped peppermint candies on a pink plate", focusY=0.5)),
  sh("sh2", "l1", icon("cigarette-off", "INSTEAD OF SMOKING", "#FF3B30"), "sold"),
  sh("sh3", "l2", tw("Vienna,", "1927", 10)),
  sh("sh4", "l3", tw("PfeffErminZ →", "PEZ", 10)),
  sh("sh5", "l4", icon("flame", "SHAPED LIKE A LIGHTER", "#FFD400")),
  sh("sh6", "l5", tw("America:", "1952", 10)),
  sh("sh7", "l6", icon("smile", "CARTOON HEADS, 1955", "#20FFF6"))],
  "Pez Was Sold to Adults as an Alternative to Smoking",
  "Pez wasn't made for kids. It was sold to adults as an alternative to smoking.\nEduard Haas created the pressed peppermint in Vienna in 1927, naming it from the German Pfefferminz: P, E, Z. The first dispenser, in 1949, was shaped like a cigarette lighter and sold as a breath mint instead of tobacco. In 1955 came the cartoon heads, for children.",
  ["pez", "candy", "history"], ["pez history", "pez alternative to smoking", "pez name meaning", "Eduard Haas pez", "pez dispenser history"],
  "Pez wasn't made for kids. It was sold to adults as an alternative to smoking.", "Motion-graphics explainer on Pez's origin as an adult peppermint.", [(U, T)])
