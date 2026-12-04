# Reusable Bible Character Study Worksheet: single source (HTML, DOCX and fillable PDF all derive from this).
# Item types:
#  ("h2", text, intro|None)   ("h3", text)   ("note", title|None, text)   ("p", text)
#  ("f", label, lines, fid, hint|None)           lined writing area
#  ("row", [(label, lines, fid, weight), ...])   fields side by side
#  ("chk", label, [options], fid, "v"|"h")       checkboxes (one fid per option: fid_1, fid_2 ...)
#  ("blk", title, [items])                       a repeatable evidence block (fids get the block's suffix)
TITLE = "Reusable Bible Character Study Worksheet"
SUBTITLE = "One worksheet for any person in Scripture, whether Scripture gives a few verses or many chapters"
KICKER = "STUDY IT YOURSELF"

def blk(title, items, suffix):
    out = []
    for it in items:
        t = it[0]
        if t == "f":
            out.append(("f", it[1], it[2], it[3] + suffix, it[4] if len(it) > 4 else None))
        elif t == "row":
            out.append(("row", [(a, b, c + suffix, d) for a, b, c, d in it[1]]))
        elif t == "chk":
            out.append(("chk", it[1], it[2], it[3] + suffix, it[4]))
        else:
            out.append(it)
    return ("blk", title, out)

KNEW = [("f", "Reference", 1, "k_ref"), ("f", "Exact evidence", 3, "k_ev"),
        ("f", "What this establishes", 2, "k_est"), ("f", "What this does NOT establish", 2, "k_not")]
LATER = [("row", [("Later passage", 1, "l_pas", 1), ("Who is speaking or writing?", 1, "l_who", 1), ("To whom?", 1, "l_to", 1)]),
         ("f", "What does the later passage say about this person?", 3, "l_say"),
         ("chk", "Does this passage say the person knew this earlier?", ["Yes", "No", "The text does not say"], "l_knew", "h"),
         ("chk", "Where should this later passage function in my study?",
          ["Told and Knew", "What the Text Says", "Place in God’s Storyline", "Program-Safe Application", "Go Deeper", "Other"], "l_fn", "h")]
SAYS = [("f", "Coherent subject / event / statement", 1, "s_sub"),
        ("row", [("Reference", 1, "s_ref", 1), ("Who speaks or acts?", 1, "s_who", 1)]),
        ("f", "What does the text explicitly establish?", 3, "s_est"),
        ("chk", "Is this explicit statement, ordinary context, or inference?", ["Explicit statement", "Shown by immediate context", "Inference"], "s_kind", "h"),
        ("f", "If Inference: what exact evidence supports it?", 2, "s_inf")]
SPARE = [("f", "Subject or statement", 1, "x_sub"),
         ("row", [("Reference", 1, "x_ref", 1), ("Who speaks, writes or acts?", 1, "x_who", 1)]),
         ("f", "Exact evidence", 2, "x_ev"),
         ("f", "What this establishes", 2, "x_est"),
         ("f", "What this does NOT establish", 2, "x_not")]

PAGES = [
 # 1
 [("note", "HOW TO USE THIS WORKSHEET",
   "Work in order. Quote Scripture exactly and give the reference. **If Scripture does not supply an answer, leave the field blank. A blank field can be a correct answer. Scripture may simply not tell us.** Need more room? Copy any page; the last page holds spare evidence blocks."),
  ("h2", "1. Person I Am Studying", None),
  ("f", "Person", 1, "person"),
  ("f", "Other names or name forms Scripture uses", 1, "names"),
  ("f", "Primary passages", 2, "primary"),
  ("f", "Other passages that mention this person", 2, "other_pas"),
  ("f", "Scope of my study", 3, "scope", "What am I studying about this person, and which larger subjects am I deliberately leaving outside this study?")],
 # 2
 [("h2", "2. At a Glance", "Fill in only what Scripture explicitly supplies."),
  ("note", None, "**If Scripture does not supply an answer, leave it blank. Do not guess merely to complete the worksheet.**"),
  ("row", [("Name / names", 1, "g_name", 1), ("Role / office explicitly stated", 1, "g_role", 1)]),
  ("f", "Family / relationships explicitly stated", 2, "g_fam"),
  ("f", "Period / life periods explicitly stated", 2, "g_per"),
  ("f", "Places / setting", 2, "g_pl"),
  ("f", "Principal passages", 2, "g_pas"),
  ("h2", "3. Context", "Settle the setting before you ask what the account teaches."),
  ("f", "When and where?", 3, "c_when")],
 # 3
 [("f", "What came before?", 3, "c_before"),
  ("f", "Who is speaking or writing, and to whom?", 3, "c_who"),
  ("f", "Where does this person stand in the biblical narrative?", 3, "c_stand"),
  ("f", "Additional textual context (optional)", 2, "c_add"),
  ("h3", "Are there multiple substantial accounts of the same event that need to be kept distinct?"),
  ("chk", None, ["Yes", "No, not needed"], "c_multi", "h"),
  ("p", "If yes, name each account and where it stands. Do not require three accounts."),
  ("f", "Account 1", 1, "c_a1"), ("f", "Account 2", 1, "c_a2"), ("f", "Account 3", 1, "c_a3")],
 # 4
 [("h2", "4. What Was This Person Told?", "Keep the four ways a person is spoken to or spoken of apart. Copy the words of the text."),
  ("h3", "What did God directly tell this person?"),
  ("f", "Reference", 1, "t1_ref"), ("f", "Exact evidence", 3, "t1_ev"),
  ("h3", "What did another person tell this person?"),
  ("row", [("Reference", 1, "t2_ref", 1), ("Speaker", 1, "t2_spk", 1)]),
  ("f", "Exact evidence", 3, "t2_ev")],
 # 5
 [("h3", "What was said about this person to someone else?"),
  ("row", [("Reference", 1, "t3_ref", 1), ("Speaker", 1, "t3_spk", 1), ("Audience", 1, "t3_aud", 1)]),
  ("f", "Exact evidence", 3, "t3_ev"),
  ("h3", "What was said to a group that included this person?"),
  ("row", [("Reference", 1, "t4_ref", 1), ("Group", 1, "t4_grp", 1)]),
  ("f", "Exact evidence", 3, "t4_ev"),
  ("chk", "Does Scripture actually say the person heard or knew something that was spoken about them?", ["Yes", "No", "The text does not say"], "t_knew", "h"),
  ("f", "Passage that says so, if you checked Yes", 1, "t_knew_ref")],
 # 6
 [("h2", "5. What Did This Person Know or Believe?",
   "Do not ask what this person must have known. Ask what Scripture explicitly states or records this person saying that establishes what the person knew or believed. Add blocks as needed."),
  blk("Evidence block 1", KNEW, "_1"), blk("Evidence block 2", KNEW, "_2")],
 # 7
 [blk("Evidence block 3", KNEW, "_3"), blk("Evidence block 4", KNEW, "_4")],
 # 8
 [("h2", "6. What Does Scripture Reveal Only Later?", "A later passage may be true about the person without saying the person knew it. Add blocks as needed."),
  blk("Later passage 1", LATER, "_1"), blk("Later passage 2", LATER, "_2")],
 # 9
 [("h2", "7. What the Text Says", "Group the evidence by coherent subject. Use as many blocks as the evidence needs; do not aim for a set number."),
  blk("Evidence block 1", SAYS, "_1"), blk("Evidence block 2", SAYS, "_2")],
 # 10
 [blk("Evidence block 3", SAYS, "_3"), blk("Evidence block 4", SAYS, "_4")],
 # 11
 [("h2", "8. What the Text Does Not Say", "Before writing a conclusion, have I:"),
  ("chk", None, ["Assigned a motive Scripture never gives?", "Assigned an emotion Scripture never gives?", "Assumed what the person knew?",
                 "Turned another person’s statement into narrator fact?", "Resolved an ambiguity Scripture leaves unresolved?",
                 "Read later revelation backward?", "Imported tradition into the account?", "Created chronology Scripture does not establish?",
                 "Turned a group statement into an individual statement?", "Turned an individual statement into a universal command?",
                 "Made a popular characterization control the evidence?"], "d_chk", "v"),
  ("p", "Check a box if you did it, then go back and correct the work. Leave a box clear when you did not."),
  ("f", "Claims I must NOT make from the evidence I currently have", 6, "d_not")],
 # 12
 [("h2", "9. Place in God’s Storyline", "The evidence comes before the label."),
  ("h3", "Passages that establish this person’s biblical placement"),
  ("f", "1.", 1, "p_1"), ("f", "2.", 1, "p_2"), ("f", "3.", 1, "p_3"), ("f", "4.", 1, "p_4"),
  ("chk", "Placement conclusion", ["Before Israel", "Israel’s Line", "The Hinge: Acts", "The Mystery Line", "Not yet determined from the evidence"], "p_cat", "v"),
  ("note", None, "**Do not select a category first and then force the evidence to support it.** The category is a conclusion. “Israel’s line” is this press’s summary and not a Bible phrase."),
  ("f", "How the passages above lead to this conclusion", 3, "p_why")],
 # 13
 [("h2", "10. Program-Safe Application", None),
  ("h3", "What does the narrative or text show?"),
  ("f", "What can I legitimately observe from the person’s recorded words, actions, responses or circumstances?", 4, "a_show"),
  ("h3", "What belongs specifically to this person’s setting?"),
  ("chk", None, ["Command", "Promise", "Covenant provision", "Office", "Commission", "Sign", "Miracle", "Inheritance", "National instruction", "Other setting-specific material"], "a_set", "h"),
  ("f", "What must I NOT transfer automatically to myself or another audience?", 4, "a_not"),
  ("h3", "Optional: what does later Scripture say to its own audience?"),
  ("p", "Use this only when it applies. Does later Scripture explicitly turn this person, event or account toward another audience? You do not have to fill it."),
  ("row", [("Passage", 1, "a_pas", 1), ("Audience", 1, "a_aud", 1)]),
  ("f", "What does it actually say?", 2, "a_say")],
 # 14
 [("h2", "11. Final Character Summary", "Only after the evidence work is complete."),
  ("h3", "What can I responsibly say about this person from Scripture?"),
  ("f", "Three things Scripture clearly establishes: 1.", 1, "z_1"), ("f", "2.", 1, "z_2"), ("f", "3.", 1, "z_3"),
  ("f", "One assumption or popular claim I should avoid unless I find stronger evidence", 2, "z_assume"),
  ("f", "One unresolved textual question", 2, "z_q"),
  ("f", "One passage or subject I need to study further", 2, "z_more"),
  ("f", "One legitimate application supported by the text", 2, "z_app")],
 # 15
 [("h2", "12. Build Your Finished Character Study", "Before you write it out, check that each part is ready."),
  ("chk", None, ["Title and subtitle are text-controlled", "Primary Scripture identified", "Scope established", "At a Glance completed only where evidence exists",
                 "Context established", "Told and Knew distinguished", "What the Text Says organized by coherent subjects",
                 "What the Text Does Not Say identifies meaningful boundaries", "Biblical placement demonstrated before labeling",
                 "Application respects the person’s setting", "Later Scripture kept in its own context",
                 "Larger doctrinal subjects directed to further study"], "b_chk", "v"),
  ("note", None, "A finished study has these parts in this order: Title / Person, Primary Scripture, Scope, At a Glance, Context, What This Person Was Told and Knew, What the Text Says, What the Text Does Not Say, Place in God’s Storyline, Program-Safe Application, Go Deeper. Optional parts stay optional.")],
 # 16
 [("h2", "Spare Evidence Blocks", "Print this page as many times as you need, for any subject."),
  blk("Spare block A", SPARE, "_a"), blk("Spare block B", SPARE, "_b")],
]
