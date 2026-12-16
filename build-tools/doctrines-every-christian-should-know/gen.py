import sys
S = lambda t: f'<p class="sc"><b>Key Scriptures:</b> {t}</p>'
def e(h,body,sc): return f'<div class="e"><h3>{h}</h3><p>{body}</p>{S(sc)}</div>'
p1 = [
("God","There is one true God, eternally existing as Father, Son, and Holy Spirit. God is holy, righteous, sovereign, faithful, and unchanging in His character.","Deuteronomy 6:4; Matthew 28:19; 2 Corinthians 13:14"),
("Scripture","The Scriptures are inspired by God and constitute His authoritative written revelation. Because Scripture is God’s Word, its distinctions must be respected rather than erased.","2 Timothy 3:16–17; 2 Peter 1:20–21"),
("Jesus Christ","Jesus Christ is fully God and truly man. He entered human history, died, was buried, rose bodily from the dead, and now lives exalted at the right hand of God.","John 1:1, 14; Philippians 2:5–11; 1 Corinthians 15:3–4"),
("Humanity and Sin","Humanity is fallen and sinful and cannot establish righteousness before God through human merit or religious works.","Romans 3:9–23; 5:12"),
("The Death and Resurrection of Christ","Christ’s death and bodily resurrection are objective historical realities central to God’s redemptive purpose. The fullness of what God later reveals concerning the believer’s identification, position, and standing in Christ must be understood within its proper revelatory context.","1 Corinthians 15:3–4"),
("God’s Faithfulness","God remains faithful to His Word and purposes. Promises made to a particular people do not need to be reassigned to another people in order for those promises to be fulfilled.","Romans 11:25–29"),
]
p2 = [
("Salvation by Grace Through Faith","Under God’s present administration, salvation is received by grace through faith apart from works. The believer rests in the finished work of Christ rather than religious performance as the basis of acceptance before God.","Ephesians 2:8–9; Romans 3:24–28; Titus 3:5"),
("The Gospel","The gospel proclaimed through Paul’s ministry centers upon Christ’s death for our sins, His burial, and His resurrection.","1 Corinthians 15:1–4"),
("The Body of Christ","Believing Jews and Gentiles are joined in one Body without national distinction or covenantal hierarchy.","1 Corinthians 12:13; Ephesians 2:14–16; 3:6"),
("The Believer’s Position in Christ","Members of the Body of Christ possess a heavenly position and spiritual blessings in Christ. Christian living proceeds from this God-given position rather than being the means by which that position is earned.","Ephesians 1:3; 2:4–6; Colossians 2:10"),
("The Believer and the Law","The Body of Christ is not governed by Israel’s Mosaic Law covenant as its rule of standing before God. Christian conduct flows from grace and the believer’s identity in Christ.","Romans 6:14; 7:4–6; Galatians 5:18"),
("The Believer’s Walk","Grace does not eliminate godly conduct. The believer is called to walk consistently with the position already received in Christ.","Romans 12:1–2; Ephesians 4:1; 5:1–2; Colossians 2:6–7"),
("The Believer’s Hope","The Body of Christ possesses a heavenly hope centered in Christ and the gathering of believers to Him.","1 Thessalonians 4:13–18; Philippians 3:20–21"),
]
css = open('style.css').read()
html = f'''<!doctype html><html><head><meta charset="utf-8"><title>Doctrines Every Christian Should Know</title><style>{css}</style></head><body>
<section class="page"><div class="kicker">ZAY-MARIE PRESS · DOCTRINE</div>
<h1>Doctrines Every Christian Should Know</h1>
<p class="sub">Universal Truths and Essential Truths for the Body of Christ</p>
<p class="intro">Scripture contains truths that are universal and truths that must be understood according to their particular divine program. Right division requires recognizing both.</p>
<p class="intro"><b>Universal Truths</b> remain true across programmatic boundaries. <b>Program-Specific Truths</b> concern particular audiences, callings, promises, instructions, or divine purposes.</p>
<div class="key"><div class="lbl">KEY PRINCIPLE</div><p>Right division does not divide what God has made universal, and it does not universalize what God has made program-specific.</p></div>
<h2>Part One — Universal Truths</h2>
{''.join(e(*x) for x in p1)}
<div class="foot">ZAY-MARIE PRESS FREE RESOURCES • 1</div></section>
<section class="page"><h2 class="first">Part Two — Essential Truths for the Body of Christ</h2>
{''.join(e(*x) for x in p2)}
<div class="foot">ZAY-MARIE PRESS FREE RESOURCES • 2</div></section>
<section class="page p3"><div class="mid">
<div class="confuse"><h4>Do Not Confuse Universal with Program-Specific</h4><p>The deity of Christ does not become a “Prophecy truth” simply because it appears in the Gospels. Neither does every command spoken by Christ during His earthly ministry automatically become governing instruction for the Body of Christ.</p></div>
<div class="closing"><div class="lbl">CLOSING PRINCIPLE</div><p>Where a truth appears in Scripture and whom a particular instruction governs are related questions—but they are not the same question.</p></div>
<h2 class="placed">Truth Must Be Believed—and Rightly Placed</h2>
<p class="body">Faithfulness to Scripture requires more than affirming true statements. It also requires understanding those truths according to the audience, revelatory setting, and divine program God has given them.</p>
<div class="cta"><h4>Go Deeper with The Full Framework</h4><p>Explore the complete theological architecture of the Acts Overlap Model.</p><a href="https://zaymariepress.com/full-framework.html">Explore The Full Framework</a></div>
</div><p class="copy">Copyright © 2026 Alexander S. Marien. All rights reserved. Published by Zay-Marie Press. Free for the personal use of the reader; no part may be reproduced or distributed without permission.</p>
<div class="foot">ZAY-MARIE PRESS FREE RESOURCES • 3</div></section>
</body></html>'''
open('index.html','w').write(html)
