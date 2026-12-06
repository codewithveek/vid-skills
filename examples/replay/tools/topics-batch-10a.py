import os
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, "mk.py")).read())
exec(open(os.path.join(_d, "batchlib.py")).read())

# 1 Potato chips myth
U, T = W("Potato_chip")
video("potato-chip-myth.json", "The famous potato chip origin story is a myth", "A popular story says cook George Crum invented potato chips at Moon's Lake House in Saratoga Springs on August 24, 1853, slicing potatoes extremely thin after a customer complained his fries were too thick; a 1973 ad campaign claimed the customer was Cornelius Vanderbilt. The story is today known to be a myth. The earliest known recipe is in William Kitchiner's The Cook's Oracle, published in 1817 in London. They came to be called Saratoga Chips.", "A great story with a 36-year problem.", [
  C("c1", "A popular story says cook George Crum sliced potatoes extremely thin at Moon's Lake House in 1853 after a customer complained the fries were too thick.", [S(U, T, "Frustrated, Crum sliced several potatoes extremely thin")]),
  C("c2", "A 1973 advertising campaign claimed Crum's customer was Cornelius Vanderbilt.", [S(U, T, "claiming that Crum's customer was Cornelius Vanderbilt")]),
  C("c3", "The story is today known to be a myth.", [S(U, T, "The story is today known to be a myth.")]),
  C("c4", "The earliest known recipe for potato chips is in William Kitchiner's The Cook's Oracle, published in 1817 in London.", [S(U, T, "published in 1817 in London")]),
  C("c5", "They came to be called Saratoga Chips.", [S(U, T, "They soon came to be called 'Saratoga Chips'")])],
  "The Potato Chip Story Is a Myth", [
  L("l1", "The famous story of how potato chips were invented isn't true.", ["isn't"], ["c3"], 0.35),
  L("l2", "It goes like this. In 1853, at a restaurant in Saratoga Springs, a customer sent his fries back. Too thick.", ["thick."], ["c1"], 0.3),
  L("l3", "So the cook, George Crum, sliced the potatoes paper-thin, to make a point. And the customer loved them.", ["loved"], ["c1"], 0.3),
  L("l4", "An ad campaign in 1973 even claimed the customer was the tycoon Cornelius Vanderbilt.", ["Vanderbilt."], ["c2"], 0.4),
  L("l5", "The problem? A recipe for fried potato shavings was printed in London in 1817.", ["1817."], ["c4"], 0.3),
  L("l6", "Thirty-six years earlier. The Saratoga story is now considered a myth.", ["myth."], ["c3"], 0.4)],
  "Did you believe the Saratoga story? Be honest.", ["honest."], {**YES, "label": "Believed it"}, {**NO, "label": "Never"}, [
  sh("sh1", "l1", pxb(36673642, "a bowl of potato chips", focusY=0.5)),
  sh("sh2", "l2", tw("Saratoga Springs,", "1853", 10)),
  sh("sh2b", "l2", pxb(13427809, "a bowl of crinkle-cut chips"), "restaurant"),
  sh("sh3", "l2", icon("undo-2", "SENT BACK: TOO THICK", "#FF3B30"), "sent"),
  sh("sh4", "l3", pxb(9069287, "a woman eating potato chips from a bowl", "Paper-thin")),
  sh("sh4b", "l3", icon("heart", "THE CUSTOMER LOVED THEM", "#FF3B30"), "customer"),
  sh("sh5", "l4", tw("1973 ad:", "Cornelius Vanderbilt", 12)),
  sh("sh5b", "l4", pxb(15326809, "homemade crisps in a blue bowl", "An ad campaign, not history"), "tycoon"),
  sh("sh6", "l5", icon("book-open", "RECIPE IN PRINT, LONDON", "#20FFF6")),
  sh("sh6b", "l5", tw("The Cook's Oracle:", "1817", 10), "London"),
  sh("sh7", "l6", stat("36 yrs", "before the 'invention'", "c4"))],
  "The Famous Potato Chip Origin Story Is a Myth",
  "The famous story of how potato chips were invented isn't true.\nThe legend says that in 1853, cook George Crum sliced potatoes paper-thin to annoy a customer who sent back his fries, and a 1973 ad even claimed the customer was Cornelius Vanderbilt. But a recipe for fried potato shavings was printed in London in 1817, 36 years earlier.",
  ["potatochips", "foodhistory", "mythbusting"], ["potato chip origin myth", "George Crum potato chips", "who invented potato chips", "Saratoga chips", "Cook's Oracle 1817"],
  "The famous story of how potato chips were invented isn't true.", "Motion-graphics explainer on the potato chip origin myth.", [(U, T)])

# 2 Popsicle
U, T = W("Popsicle_(brand)")
video("popsicle-accident.json", "An 11-year-old invented the popsicle by accident", "In 1905 in Oakland, California, 11-year-old Frank Epperson mixed powdered soda flavouring with water, accidentally left it on the back porch overnight with a stirring stick in it, and it froze. In 1922 he introduced it at a fireman's ball; by 1924 he had a patent for the 'Epsicle ice pop'. He renamed it Popsicle, supposedly at the insistence of his children.", "A forgotten drink on a cold porch.", [
  C("c1", "In 1905 in Oakland, 11-year-old Frank Epperson left a mix of powdered soda flavouring and water on the back porch overnight with a stirring stick in it, and it froze.", [S(U, T, "accidentally left it on the back porch overnight, with a stirring stick still in it")]),
  C("c2", "In 1922 he introduced the creation at a fireman's ball.", [S(U, T, "In 1922, he introduced the creation at a fireman's ball.")]),
  C("c3", "By 1924 he had a patent for his frozen confection, which he called the Epsicle ice pop.", [S(U, T, "which he called 'the Epsicle ice pop'")]),
  C("c4", "He renamed it Popsicle, supposedly at the insistence of his children.", [S(U, T, "supposedly at the insistence of his children")], "medium")],
  "An 11-Year-Old Invented the Popsicle", [
  L("l1", "The popsicle was invented by an eleven-year-old. By accident.", ["accident."], ["c1"], 0.35),
  L("l2", "In 1905, in Oakland, California, Frank Epperson mixed soda powder with water, with a stirring stick in the cup.", ["stick"], ["c1"], 0.3),
  L("l3", "Then he left it on the back porch. Overnight. And it froze solid, stick and all.", ["froze"], ["c1"], 0.4),
  L("l4", "He didn't sell it for years. In 1922, he finally showed it off at a fireman's ball.", ["1922,"], ["c2"], 0.3),
  L("l5", "By 1924, he had a patent. And a terrible name: the Epsicle.", ["Epsicle."], ["c3"], 0.4),
  L("l6", "His kids supposedly talked him into a better one. Pop's sicle. Popsicle.", ["Popsicle."], ["c4"], 0.4)],
  "Epsicle or Popsicle? Which name is better?", ["better?"], side("snowflake", "EPSICLE"), side("snowflake", "POPSICLE"), [
  sh("sh1", "l1", pxb(8850800, "red, white and blue ice pops", focusY=0.5)),
  sh("sh2", "l1", stat("11", "years old, the inventor", "c1"), "eleven-year-old."),
  sh("sh3", "l2", tw("Oakland,", "1905", 10)),
  sh("sh3b", "l2", pxb(39706611, "pink ice pops on ice", "Soda powder and water"), "mixed"),
  sh("sh4", "l3", icon("thermometer-snowflake", "LEFT OUT OVERNIGHT", "#20FFF6")),
  sh("sh5", "l3", pxb(39798505, "pink ice pops on a wooden board", "Frozen, stick and all"), "froze"),
  sh("sh6", "l4", tw("first shown:", "1922", 10)),
  sh("sh6b", "l4", icon("party-popper", "A FIREMAN'S BALL", "#FFD400"), "fireman's"),
  sh("sh7", "l5", tw("patented as:", "Epsicle", 10)),
  sh("sh8", "l6", tw("Pop's sicle →", "Popsicle", 10))],
  "An 11-Year-Old Invented the Popsicle by Accident",
  "The popsicle was invented by an eleven-year-old, by accident.\nIn 1905 in Oakland, Frank Epperson left a cup of soda powder and water on the porch overnight, stirring stick and all, and it froze. He showed it off in 1922 and patented it by 1924 as the \"Epsicle\". His kids supposedly talked him into Popsicle.",
  ["popsicle", "inventions", "history"], ["popsicle invented by accident", "Frank Epperson popsicle", "who invented the popsicle", "Epsicle", "popsicle history"],
  "The popsicle was invented by an eleven-year-old, by accident.", "Motion-graphics explainer on how an 11-year-old invented the popsicle.", [(U, T)])

# 3 Post-it
U, T = W("Post-it_note")
video("post-it-failed-glue.json", "Post-it Notes came from a failed super glue", "In 1968 3M scientist Spencer Silver attempted to develop a super-strong adhesive and instead accidentally created a low-tack, reusable, pressure-sensitive adhesive. In 1974 colleague Arthur Fry thought of using it to anchor his bookmark in his hymn book. 3M test-marketed it as Press 'n Peel in four cities in 1977 with disappointing results; Post-its launched across the US in 1980. The canary yellow colour was chosen by chance, from scrap paper in the lab next door.", "A glue that failed at its job.", [
  C("c1", "In 1968, 3M scientist Spencer Silver tried to make a super-strong adhesive and accidentally made a low-tack, reusable one.", [S(U, T, "attempted to develop a super-strong adhesive")]),
  C("c2", "In 1974, colleague Arthur Fry used the adhesive to anchor his bookmark in his hymn book.", [S(U, T, "to anchor his bookmark in his hymn book")]),
  C("c3", "3M test-marketed it as Press 'n Peel in 1977, with disappointing results; Post-its launched across the US in 1980.", [S(U, T, "results were disappointing")]),
  C("c4", "The canary yellow colour was chosen by chance, from scrap paper at the lab next door.", [S(U, T, "was chosen by chance, from the color of the scrap paper")])],
  "Post-its Came From a Failed Glue", [
  L("l1", "Post-it Notes started as a glue that failed.", ["failed."], ["c1"], 0.35),
  L("l2", "In 1968, 3M scientist Spencer Silver tried to make a super-strong adhesive.", ["super-strong"], ["c1"], 0.3),
  L("l3", "Instead, he made one that barely stuck. And could be peeled off and stuck again.", ["again."], ["c1"], 0.4),
  L("l4", "Six years later, his colleague Art Fry had a problem. His bookmark kept falling out of his hymn book.", ["bookmark"], ["c2"], 0.3),
  L("l5", "So he used the weak glue to make a bookmark that stayed put.", ["stayed"], ["c2"], 0.4),
  L("l6", "The first test launch, as Press 'n Peel, flopped. In 1980, renamed Post-it, it went nationwide.", ["Post-it,"], ["c3"], 0.3),
  L("l7", "And the yellow? That was the scrap paper the lab next door had lying around.", ["scrap"], ["c4"], 0.4)],
  "Yellow Post-its or colored ones? Pick a side.", ["side."], side("sticky-note", "YELLOW"), side("palette", "COLORS"), [
  sh("sh1", "l1", pxb(8004028, "a hand placing sticky notes on a wall", focusY=0.5)),
  sh("sh2", "l2", tw("3M,", "1968", 10)),
  sh("sh3", "l2", icon("flask-conical", "GOAL: SUPER-STRONG GLUE", "#20FFF6"), "super-strong"),
  sh("sh4", "l3", icon("x", "RESULT: BARELY STICKS", "#FF3B30")),
  sh("sh5", "l4", tw("Art Fry,", "1974", 10)),
  sh("sh6", "l4", icon("bookmark", "A BOOKMARK THAT FALLS OUT", "#FFD400"), "bookmark"),
  sh("sh7", "l5", pxb(6991379, "a stack of sticky notes")),
  sh("sh8", "l6", tw("Press 'n Peel →", "Post-it", 10)),
  sh("sh9", "l7", pxb(6991842, "sticky notes covering a laptop", "Yellow by accident"))],
  "Post-it Notes Came From a Glue That Failed",
  "Post-it Notes started as a glue that failed.\nIn 1968, 3M scientist Spencer Silver tried to make a super-strong adhesive and made one that barely stuck. In 1974, colleague Art Fry used it for a bookmark that stayed in his hymn book. After a flop as Press 'n Peel, Post-its launched nationwide in 1980. The yellow came from scrap paper next door.",
  ["postit", "inventions", "office"], ["post-it notes invented by accident", "Spencer Silver adhesive", "Art Fry bookmark", "why are post-it notes yellow", "Press n Peel"],
  "Post-it Notes started as a glue that failed.", "Motion-graphics explainer on how Post-it Notes came from a failed adhesive.", [(U, T)])

# 4 Velcro
U, T = W("Velcro")
video("velcro-burrs.json", "Velcro was copied from burrs on a dog", "In 1941 Swiss engineer George de Mestral returned from a hunting trip with his dog in the Alps and examined under a microscope the burdock burrs stuck to his clothes and his dog's fur. He submitted a patent in Switzerland in 1951, granted in 1955. The name is a portmanteau of the French velours (velvet) and crochet (hook). NASA is popularly and incorrectly credited with inventing it, though it was used on all Apollo missions.", "Nature's hooks, copied.", [
  C("c1", "In 1941, Swiss engineer George de Mestral returned from a hunting trip with his dog in the Alps.", [S(U, T, "a hunting trip with his dog in the Alps")]),
  C("c2", "He examined under a microscope the burdock burrs that stuck to his clothes and his dog's fur.", [S(U, T, "examined them under a microscope")]),
  C("c3", "He submitted a Swiss patent in 1951, granted in 1955.", [S(U, T, "which was granted in 1955")]),
  C("c4", "Velcro combines the French velours (velvet) and crochet (hook).", [S(U, T, "a portmanteau of two French words")]),
  C("c5", "NASA is popularly and incorrectly credited with its invention, though Velcro was used on all Apollo missions.", [S(U, T, "popularly – and incorrectly – credited with its invention")])],
  "Velcro Came From a Dog's Fur", [
  L("l1", "Velcro was copied from the burrs stuck in a dog's fur.", ["dog's"], ["c2"], 0.35),
  L("l2", "In 1941, Swiss engineer George de Mestral came home from a hunting trip in the Alps with his dog.", ["dog."], ["c1"], 0.3),
  L("l3", "His clothes and his dog's fur were covered in burrs.", ["burrs."], ["c2"], 0.3),
  L("l4", "So he put one under a microscope. Tiny hooks, catching on tiny loops.", ["hooks,"], ["c2"], 0.4),
  L("l5", "He patented his version, and named it from two French words. Velours, velvet. Crochet, hook.", ["Crochet,"], ["c3", "c4"], 0.4),
  L("l6", "People often think NASA invented it. It didn't. It just took it to the Moon.", ["Moon."], ["c5"], 0.4)],
  "Velcro shoes or laces? Pick one.", ["one."], side("footprints", "VELCRO"), side("link", "LACES"), [
  sh("sh1", "l1", pxb(8989596, "fastening a velcro strap", focusY=0.5)),
  sh("sh2", "l1", pxb(35386339, "a burdock burr up close"), "burrs"),
  sh("sh3", "l2", tw("the Alps,", "1941", 10)),
  sh("sh4", "l2", pxb(8958989, "dogs on a mountain trail", "A hunting trip in the Alps"), "hunting"),
  sh("sh5", "l3", pxb(36405931, "a gloved hand holding dry burrs")),
  sh("sh6", "l4", icon("microscope", "HOOKS AND LOOPS", "#20FFF6")),
  sh("sh7", "l5", tw("velours + crochet =", "Velcro", 10)),
  sh("sh8", "l6", icon("rocket", "NOT INVENTED BY NASA", "#FF3B30"))],
  "Velcro Was Copied From Burrs in a Dog's Fur",
  "Velcro was copied from the burrs stuck in a dog's fur.\nIn 1941, Swiss engineer George de Mestral came home from a hunting trip in the Alps covered in burrs, and put one under a microscope: tiny hooks catching on loops. He patented it and named it from the French velours (velvet) and crochet (hook). NASA didn't invent it; it just took it to the Moon.",
  ["velcro", "inventions", "biomimicry"], ["velcro invented from burrs", "George de Mestral", "who invented velcro", "velcro name meaning", "did NASA invent velcro"],
  "Velcro was copied from the burrs stuck in a dog's fur.", "Motion-graphics explainer on how burrs on a dog inspired Velcro.", [(U, T)])
