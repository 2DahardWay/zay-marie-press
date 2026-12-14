# -*- coding: utf-8 -*-
# Bible Lands Atlas: maps, phases and stops. loc: S = place named in the text; C = region named, marker is a placement; I = site uncertain.
# Stop tuple: (id, phase, label, now, lat, lon, loc, refs, happens, silent)
# bbox = (lat_south, lat_north, lon_west, lon_east)

MAPS=[]
def M(**k): MAPS.append(k)

M(id='lands',group='Lands and Empires',tab='Lands and empires',title='The Powers Around the Land',sub='Egypt, Assyria, Babylon, Persia, Greece and Rome',
  bbox=(25.5,45.0,8.0,52.5),coarse=True,legs=False,start='whole',vorder=['west','east','whole'],
  views={'whole':('The whole map',(25.5,45.0,8.0,52.5)),'east':('Mesopotamia and Persia',(28.0,38.5,38.0,52.5)),'west':('Egypt, the land and the west',(27.0,43.5,8.0,38.0))},
  phases=[('L','The Land','Canaan','#e8e8e0'),('E','Egypt','Genesis to Exodus','#d4af37'),('A','Assyria','Eighth century BC','#e5534b'),('B','Babylon','Seventh and sixth centuries BC','#b07be0'),('P','Persia','Sixth to fourth centuries BC','#3aa05f'),('G','Greece','Fourth century BC','#4f9de8'),('R','Rome','From the first century BC','#f0883a')],
  when=[('The Land','Genesis 12; the patriarchs'),('Egypt','Joseph to the Exodus'),('Assyria','Israel carried away, 722 BC'),('Babylon','Jerusalem taken, 605–586 BC'),('Persia','Cyrus’s decree, 539–538 BC'),('Greece','Fourth century BC'),('Rome','In power in the Gospels and Acts')],guided=True,span='Genesis to Acts',
  intro="See where the major powers of the biblical world stood in relation to the Land, when they enter the biblical story, and what happened there.",
  silent=["Daniel 2 and 7 describe four kingdoms; Daniel 8 names “Media and Persia” and “Grecia.” This map does not choose which power the fourth kingdom of Daniel 2 and 7 is.","Dates are approximate and follow the usual dating of the empires; the text itself gives regnal years, not calendar dates.","A marker is a placement: Egypt and Greece are lands, not cities, and the map places each at a point in the land.","Where and When on each card are the map’s orientation. What Happened and the passages come from the text, and the map does not turn its orientation into a biblical statement.","The order of the stops is the order the powers enter the biblical story. It is not a succession in which each power replaced the one before, and the map draws no empire borders and does not show which power held which land in any year.","Modern locations are orientation aids. An ancient land or city is not the same thing as a modern state, and the map does not say it is."])
M(id='israel',group='Lands and Empires',tab='The land of Israel',title='The Land of Israel',sub='Dan to Beersheba, and the lands east of the Jordan',
  bbox=(30.3,33.5,33.6,36.3),start='whole',vorder=['jerusalem','north','centre','south','whole'],legs=False,regional=True,zoom=('jerusalem',['is-jerusalem','is-olivet','is-moriah','is-zion']),
  views={'whole':('The whole land',(30.3,33.5,33.6,36.3)),'north':('Galilee and the north',(32.3,33.5,34.7,36.3)),'centre':('Jezreel to Judah',(31.2,32.7,34.5,36.2)),'south':('The south',(30.3,31.7,33.6,35.9)),'jerusalem':('Jerusalem and its hills',(31.755,31.805,35.205,35.265))},
  phases=[('A','The North','Dan to Carmel','#d4af37'),('B','Jezreel and Samaria','Megiddo to Bethel','#e5534b'),('C','Judah and the Coast','Joppa to Gaza','#4f9de8'),('D','The South','Beersheba to Kadesh','#3aa05f'),('E','East of the Jordan','Gilead and Moab','#b07be0'),('F','Mountains and Rivers','Hills and watercourses','#8fb86a')],
  regions={
   'A':dict(where="The northern part of the Land, from Dan and Mount Hermon down past the sea of Chinnereth to Mount Tabor and Mount Carmel.",why="Dan is the north end of the line that names the whole Land, so these places give the reader the north and the hills and lake around which many later scenes are set."),
   'B':dict(where="The middle of the Land: the Jezreel plain and Mount Gilboa, and the hill country south of them through Samaria and Shechem to Shiloh and Bethel.",why="Many accounts of Israel’s judges and kings are set on this ground, so knowing it lets the reader see which stories share the same stretch of country."),
   'C':dict(where="The hill country around Jerusalem, the descent east to Jericho and En-gedi, and the coastal plain from Joppa south to Gaza.",why="Jerusalem, Bethlehem, Hebron and Jericho lie close together in the hills, while Joppa, Gath and Gaza lie toward the sea, so the reader can see how near the hills and the coast are."),
   'D':dict(where="The southern edge of the Land, from Gerar and Beersheba out to Kadesh-barnea and the river of Egypt.",why="Beersheba is the south end of the line that names the whole Land, and these places show where the Land meets the wilderness in the south."),
   'E':dict(where="The country east of the Jordan, in Gilead and Moab, from Ramoth-gilead in the north to Dibon in the south.",why="Several accounts name the Jordan as a line between the Land to the west and the country east of it, so these places show which accounts are set across the river."),
   'F':dict(where="Not one area but a set of landmarks across the whole Land: the hills of Jerusalem and the mountains of Moab, and the rivers and brooks from the Kishon and the Kanah to the Jordan, the Arnon, the Zered and the Besor.",why="The text uses mountains and watercourses as landmarks and borders, so learning them gives the reader lines by which other places are placed."),
  },
  lines=[('Kishon',[(32.55,35.33),(32.60,35.20),(32.66,35.11),(32.72,35.07),(32.80,35.03)]),('Kanah',[(32.17,35.12),(32.15,35.00),(32.12,34.92),(32.10,34.84)]),('Jabbok',[(31.95,35.95),(32.07,35.93),(32.17,35.82),(32.17,35.65),(32.15,35.55)]),('Arnon',[(31.40,36.05),(31.46,35.88),(31.48,35.72),(31.47,35.58)]),('Zered',[(30.95,35.85),(31.02,35.70),(31.10,35.55),(31.15,35.47)]),('Besor',[(31.17,34.85),(31.28,34.65),(31.38,34.50),(31.45,34.39)])],
  when=[('The patriarchs','Abraham to Joseph'),('The conquest and the judges','Joshua to Samuel'),('The united kingdom','Saul, David and Solomon'),('The divided kingdom','Israel and Judah'),('Exile and return','Babylon to Ezra and Nehemiah')],
  intro="Dan to Beersheba is the Old Testament’s own way of naming the whole Land. This map helps you find the places the text names within their setting in the Land and see how they lie beside one another. Explore the Land by region, or choose any place directly.",
  silent=["The streams are drawn along the modern watercourses that match the text’s names and are approximate; the text names them and does not trace their courses.","The tribal boundaries, the border between Israel and Judah after Solomon, and the provinces of the empires are described in words in the text; this map draws none of them.","Many sites are known only by a modern proposal; each is tagged Inferred and the stop says so.","The map shows only places the text names, and it does not rank them or say which events happened where beyond what each passage states.","The six regions are a grouping this map uses to help a reader learn the Land. They are not tribal or political boundaries, the text does not draw them, and the map draws no region borders.","Nearby is measured between the map’s markers, and some markers are placements. It is an aid to orientation, not an exact distance, and two places that lie near each other are not thereby linked in the text.","Distance measurements are approximate straight-line distances between locations as placed on this map. They do not represent ancient roads, travel routes, or the distance a biblical traveler actually journeyed.","Numbers identify markers on the map. They do not give a biblical order, a journey or a date.","The strip of periods is secondary orientation. A place can matter in more than one period, and the map does not assign each place to one.","Modern locations are orientation aids. Modern names, and the countries shown with them, are not designations Scripture supplies, and a modern site is not an exact identification where the stop says it is proposed."])
M(id='routes',group='Routes into the Promised Land',tab='Exodus and conquest',title='From Egypt to the Land',sub='The exodus, the wilderness, the east bank and the conquest',
  bbox=(27.8,33.3,31.4,36.1),start='whole',journey=True,vorder=['sinai','south','canaan','whole'],
  views={'whole':('The whole route',(27.8,33.3,31.4,36.1)),'sinai':('Egypt to Sinai',(27.9,31.0,31.5,34.8)),'south':('Kadesh and Edom',(29.9,31.9,33.9,36.0)),'canaan':('Canaan',(31.4,33.25,34.8,36.0))},
  phases=[('X','Out of Egypt','Rameses to the sea','#d4af37'),('W','The Wilderness','Marah to Mount Hor','#4f9de8'),('T','East of the Jordan','Heshbon and Nebo','#b07be0'),('C','The Conquest','Gilgal to Shechem','#e5534b')],
  stages={
   'X':dict(change="Israel goes out on the night of the Passover, is led by the way of the wilderness and not the way of the Philistines, and is brought through the sea while the Egyptians are drowned."),
   'W':dict(change="From the sea the stops run through the wilderness to the mount at Sinai, then to Kadesh, where the people refuse to go up and the forty years are named, and on to Mount Hor, where Aaron dies."),
   'T':dict(change="East of the Jordan, Israel defeats Sihon and dwells in the cities of the Amorites, and Moses goes up Mount Nebo, sees the land and dies there."),
   'C':dict(change="Israel crosses the Jordan on dry ground and encamps at Gilgal, takes Jericho and Ai, defeats the five kings at Gibeon and the northern kings at Hazor, and gathers at Shechem."),
  },
  when=[('Out of Egypt','The night of the Passover'),('The wilderness','Forty years (Numbers 14:33)'),('East of the Jordan','The last year of Moses'),('The conquest','Joshua')],
  intro="Israel leaves Egypt, crosses the wilderness and enters the land. The map follows the stations the books name. Many sites are disputed, and each stop says how firm its placement is.",
  silent=["The date of the exodus is argued among interpreters, and the text gives the interval of 480 years in 1 Kings 6:1 without fixing a calendar year; the map takes no side.","The wilderness stations (Numbers 33) are named more fully than the map shows; the map marks the stops the narrative stays at.","Most placements in Sinai are traditional or proposed; the lines show the order of the stations, not the roads.","The route lines show the atlas’s sequence of stops. They are not claims about exact ancient roads, and the map gives no distances, travel times or days’ journeys.","The four stages group the stops of the journey. They are not territories, and the map draws no border around them.","Modern locations are orientation aids. Modern names, and the countries shown with them, are not designations Scripture supplies, and a modern site is not an exact identification where the stop says it is proposed or traditional."])
M(id='david',group='Bible Story Maps',tab='David',title='David',sub='From Bethlehem to Jerusalem',
  bbox=(31.30,32.00,34.65,35.65),start='whole',vorder=['jerusalem','shephelah','whole'],
  views={'whole':('The whole map',(31.30,32.00,34.65,35.65)),'shephelah':('The Shephelah and Judah',(31.30,31.95,34.65,35.60)),'jerusalem':('Jerusalem and Bethlehem',(31.65,31.90,35.10,35.35))},
  story=True,
  phases=[('A','The Shepherd and the Giant','Bethlehem and the Valley of Elah','#d4af37'),('B','Pursued by Saul','Gibeah to Ziklag','#e5534b'),('C','The King','Hebron and Jerusalem','#4f9de8')],
  stages={
   'A':dict(where="The opening of David’s story on this map: the LORD’s choice of David among Jesse’s sons, and the contest with the Philistine champion. It is told at two places, Bethlehem in the hills and the Valley of Elah in the Shephelah."),
   'B':dict(where="The long middle of the story on this map: from the time Saul turns against David to the time David dwells in Philistine country. Its six places lie in the hills north of Jerusalem, in the Shephelah, on the shore of the Dead Sea and in the south-west.",
    change="At Nob David is asked why he is alone (1 Samuel 21:1). At Adullam a company gathers to him (1 Samuel 22:1–2), and from Ziklag he dwells in the country of the Philistines (1 Samuel 27:5–7)."),
   'C':dict(where="The end of the story on this map: David is made king, first at Hebron and then at Jerusalem, the city he takes and calls the city of David.",
    change="At Hebron the men of Judah anoint David king over Judah, and the elders of Israel then anoint him king over Israel (2 Samuel 2:4; 5:3). He then takes Jerusalem and dwells there (2 Samuel 5:7, 9)."),
  },
  when=[('The shepherd','The anointing and the giant',['d-bethlehem','d-elah']),('Pursued by Saul','Years in the wilderness and in Philistia',['d-gibeah','d-nob','d-gath','d-adullam','d-engedi','d-ziklag']),('King at Hebron','Seven and a half years',['d-hebron']),('King at Jerusalem','Thirty-three years (2 Samuel 5:5)',['d-jerusalem'])],
  intro="The story of David follows the places where he was anointed, fought, fled and ruled. The markers sit in Judah, the Shephelah and the hills around Jerusalem.",
  silent=["The text gives lengths of reigns but not dates; the map keeps the order of events and nothing more.","Several sites (Adullam, Ziklag, Nob) have proposed locations, each marked on the map as a placement.","Lines connect the atlas’s story sequence. They do not claim that Scripture describes a direct journey between every pair of displayed places or that the line follows an ancient road."])
M(id='samson',group='Bible Story Maps',tab='Samson',title='Samson',sub='Zorah to Gaza',
  bbox=(31.35,31.95,34.30,35.30),start='whole',vorder=['coast','whole'],
  views={'whole':('The whole map',(31.35,31.95,34.30,35.30)),'coast':('Gaza and Ashkelon',(31.35,31.80,34.30,34.80))},
  story=True,hero='Samson',unit='scene',
  phases=[('A','The Call and the Feats','Zorah to Etam','#d4af37'),('B','The Betrayal and the End','Sorek and Gaza','#e5534b')],
  stages={
   'A':dict(where="The first half of Samson’s story on this map (Judges 13–15): the announcement of his birth and the Spirit’s first moving at Zorah, his dealings with the Philistines at Timnath and Ashkelon, and the binding at Etam and the jawbone at Lehi.",
    geo="The four scenes lie between the hill country and the coast: Zorah in the foothills west of Jerusalem, Timnath a little west of it, Ashkelon on the coast, and Etam and Lehi in the hills of Judah, where the marker is a placement."),
   'B':dict(where="The last part of Samson’s story on this map (Judges 16): Gaza at night, Delilah in the valley of Sorek, and the return to Gaza as a prisoner.",
    geo="The three scenes lie at the two ends of the map: Gaza on the coast, and the valley of Sorek near Zorah, where the marker is a placement. Gaza is the setting of two of the three scenes."),
  },
  when=[('Under the Philistines','Forty years (Judges 13:1)',['sm-zorah']),('Samson judged Israel','Twenty years (Judges 15:20; 16:31)',['sm-etam','sm-gaza2'])],
  startp="Follow Samson from Zorah through the places connected with his conflicts with the Philistines, to Gaza and the valley of Sorek, and to Gaza again.",
  tlnote="Where? On the map. When in the story? Along this strip. The text gives the lengths of the two periods, not calendar dates, and does not say how the twenty years fall within the forty. A part of the strip is marked when the scene’s own passage states it. Choose a part of the strip to go to its first scene.",
  intro="The mapped story moves between places in Israel’s hill country and places connected with the Philistines on the coastal plain, from Zorah to Gaza.",
  silent=["The Book of Judges gives no calendar dates; the map shows the order of the accounts.","Etam, Lehi and the valley of Sorek are named but not fixed, and each is marked as a placement.","Lines connect the atlas’s story sequence. They do not claim that Scripture describes a direct journey between every pair of displayed scenes or that the line follows an ancient road.","A place may appear more than once in the atlas’s story sequence when Scripture records different scenes there. Gaza is the setting of two scenes on this map, and each has its own card."])
M(id='ruth',group='Bible Story Maps',tab='Ruth',title='Ruth',sub='Moab and Bethlehem',
  bbox=(31.25,31.95,35.05,36.05),start='whole',vorder=['bethlehem','whole'],
  views={'whole':('Moab and Bethlehem',(31.25,31.95,35.05,36.05)),'bethlehem':('Bethlehem',(31.65,31.76,35.15,35.26))},
  story=True,hero='Ruth',unit='scene',pn=True,begin='Begin in Moab',
  phases=[('A','In Moab','Ruth 1:1–5','#aab4c4'),('B','The Road Back','Ruth 1:6–22','#d4af37'),('C','In Bethlehem','Ruth 2–4','#4f9de8')],
  stages={
   'A':dict(where="The opening of Ruth’s story (Ruth 1:1–5): a famine sends a family from Bethlehemjudah into the country of Moab, where the sons marry women of Moab and the men die.",
    geo="One scene, on the plateau east of the Dead Sea. The text names the country of Moab and no town in it, so the marker is a placement."),
   'B':dict(where="The return (Ruth 1:6–22): Naomi hears in Moab that the LORD has visited his people and sets out, Orpah goes back, and Naomi and Ruth come to Bethlehem.",
    geo="One scene, and the only large movement on the map. The marker is a placement between Moab and Bethlehem, near the Dead Sea. The text names no road and no stops on the way."),
   'C':dict(where="The rest of the book (Ruth 2–4) stays at Bethlehem: Ruth gleans in the barley harvest, goes to Boaz at the threshing floor, and Boaz settles the matter of the nearer kinsman in the gate.",
    geo="Three scenes in one setting. They share the Bethlehem marker, and each has its own card. The text names the town; it does not say where in or around it the field, the threshing floor or the gate lay, and the map does not place the three apart."),
  },
  when=[('A famine','“In the days when the judges ruled” (Ruth 1:1)',['ru-moab']),('Barley harvest','Ruth 1:22; 2:23',['ru-road','ru-fields']),('Obed born','Ruth 4:13–17',['ru-gate'])],
  startp="Follow the story from Moab, along the return to Bethlehem, and through the Bethlehem scenes of harvest, the threshing floor, and the city gate.",
  tlnote="Where? On the map. When in the story? Along this strip. The book dates itself only to “the days when the judges ruled” and gives no calendar dates. A part of the strip is marked when the scene’s own passage states it. Choose a part of the strip to go to its first scene.",
  intro="The mapped story makes one large movement, from Moab back to Bethlehem. After that its scenes stay in the setting of Bethlehem: the barley harvest, the threshing floor and the gate.",
  silent=["The book dates itself only to “the days when the judges ruled,” and the map adds no calendar date.","The text names the country of Moab and no town in it, and it names no stops on the way back. The markers for Moab and for the return are placements.","The text does not name the field where Ruth gleaned, and it does not fix the site of the threshing floor or the gate. Separate scenes around Bethlehem do not mean Scripture fixes a precise site for every scene. The last three scenes share one marker, and each has its own card.","Lines connect the atlas’s story sequence. They do not claim to reconstruct every movement or an exact ancient road."])
M(id='elijah',group='Bible Story Maps',tab='Elijah and Elisha',title='Elijah and Elisha',sub='Gilead, Carmel, Horeb and the Jordan',
  bbox=(28.30,33.75,33.60,36.60),start='north',vorder=['jordan','north','whole'],
  story=True,min=True,pn=True,hero='Elijah and Elisha',unit='scene',begin='Begin with Elijah',
  mgroups={'A':'Elijah','B':'Elijah','C':'Transition','D':'Elisha'},mover={'e-jezreel2':'Elijah'},
  views={'north':('Israel and Syria',(31.00,33.75,33.90,36.60)),'jordan':('The Jordan Valley',(31.70,32.65,35.05,35.95)),'whole':('From Horeb to Damascus',(28.30,33.75,33.60,36.60))},
  phases=[('A','Drought and Carmel','Elijah in the north','#d4af37'),('B','Flight and Horeb','Beersheba and Horeb','#4f9de8'),('C','Elisha Called, Elijah Taken','Abel-meholah to the Jordan','#b07be0'),('D','The Ministry of Elisha','Shunem to Damascus','#3aa05f')],
  stages={
   'A':dict(where="Elijah’s ministry in the kingdom of Ahab (1 Kings 16:29 to 18:46). He announces that there will be no dew nor rain, is fed at the brook Cherith and at Zarephath, meets the prophets of Baal on Mount Carmel, and runs before Ahab to Jezreel.",
    geo="Five scenes. Tishbe and the brook Cherith are placed in Gilead, east of the Jordan; Zarephath lies on the coast to the north, outside Israel; Carmel and Jezreel are in the north of Israel. The Tishbe and Cherith markers are placements."),
   'B':dict(where="Elijah’s flight from Jezebel’s threat (1 Kings 19:1–18). He comes to Beersheba, goes a day’s journey into the wilderness, and then for forty days and forty nights to Horeb, where the LORD speaks to him and gives him commands.",
    geo="Two scenes in the south. Beersheba lies at the southern edge of Judah; the Horeb marker follows the traditional Sinai site, far to the south-west. The map draws no road between them."),
   'C':dict(where="This part spans the period between Elisha’s call and Elijah’s taking up. Not every scene in the part includes both Elijah and Elisha. Elijah is told at Horeb to anoint Elisha, finds him plowing and casts his mantle upon him (1 Kings 19:16, 19–21). The Naboth scene at Jezreel (1 Kings 21) names Elijah and not Elisha. In 2 Kings 2 the two go to Bethel, Jericho and the Jordan, where Elijah is taken up and Elisha takes up his mantle.",
    geo="Five scenes at five places: Abel-meholah in the Jordan valley, Jezreel in the north, Bethel in the hill country, and Jericho and the Jordan in the valley. The Abel-meholah and Jordan markers are placements. Jezreel also appears in the first part, and Bethel and Jericho appear again in the last; each of those markers carries a scene count."),
   'D':dict(where="The scenes of Elisha’s ministry from 2 Kings 2:15 to 8. After Elijah is taken up, Elisha heals the spring at Jericho and is mocked at Bethel; the scenes of 2 Kings 4 to 8 follow, and the last brings him to Damascus in Syria.",
    geo="Six scenes at six places: Jericho and Bethel again (their markers are shared with the transition part), Shunem, Dothan and Samaria in the north of Israel, and Damascus, north-east of the Land beyond the Jordan."),
  },
  when=[('Ahab and Jezebel','1 Kings 16:29–33',['e-tishbe']),('Elijah’s ministry','1 Kings 17 – 2 Kings 2',['e-cherith','e-zarephath','e-carmel','e-jezreel','e-beersheba','e-horeb','e-abel','e-jezreel2','e-bethel','e-jericho','e-jordan']),('Elisha’s ministry','2 Kings 2 – 13',['e-jordan','e-jericho2','e-bethel2','e-shunem','e-dothan','e-samaria','e-damascus'])],
  tlnote="Where? On the map. When in the ministries? Along this strip. Kings dates events by the reigns of its kings, not by calendar years, and the strip gives only the passages each period covers. Choose a part of the strip to go to its first scene. The strip does not match the four ministry parts above the map.",
  startp="Follow Elijah from Gilead through Carmel and Horeb, the transition involving Elijah and Elisha at the Jordan, and Elisha’s ministry through Israel and into Syria.",
  intro="The map follows Elijah’s ministry in the north, the transition at the Jordan in which Elijah is taken up and Elisha takes up his mantle, and then Elisha’s ministry through Israel and into Syria. Each of the 18 scenes says whose ministry it belongs to.",
  silent=["Kings dates events by the reigns of kings, not by calendar years; the map keeps the order of the accounts, and the numbers are the atlas’s scene order.","The text calls Elijah “the Tishbite” and says he was “of the inhabitants of Gilead” (1 Kings 17:1); it names no town for his home. The brook Cherith, Abelmeholah and Horeb are named without a fixed site. The Tishbe, Cherith, Abel-meholah and Jordan markers are Inferred placements, and the Horeb marker follows the traditional Sinai site without claiming that the text locates the mount.","The text names the Jordan and says Elijah and Elisha “stood by Jordan” (2 Kings 2:7); it does not fix the point where they crossed or where Elijah was taken up. The Jordan marker is an atlas placement near Jericho.","1 Kings 21 follows the events of 1 Kings 19–20 in the text, but the atlas assigns no interval the text does not supply. The numbers give the textual order of the selected scenes and are not a dated chronology.","Jezreel, Bethel and Jericho each appear twice because different scenes occur there. Each has one marker with a scene count, and each scene has its own card.","A place tagged Named is named in the text. That does not mean its exact ancient site is fixed.","Lines connect the atlas’s ministry sequence. They do not claim to reconstruct every movement or an exact ancient road."])
M(id='acts11',group='The Book of Acts',tab='Acts 11:19–26',title='Antioch, Cyprus and Phenice',sub='The places named in Acts 11:19–26',
  bbox=(31.2,37.6,21.0,37.4),coarse=False,legs=False,start='region',vorder=['region','whole'],pg=True,
  views={'region':('Phenice, Cyprus and Antioch',(31.3,37.5,31.6,37.2)),'whole':('With Cyrene',(31.0,37.6,21.0,37.4))},
  phases=[('R','Reached in verse 19','Phenice, Cyprus, Antioch','#d4af37'),('O','Home of some of the men','Cyprus, Cyrene (v. 20)','#e0884a'),('A','Where the developments gather','Antioch (vv. 19–26)','#4f9de8'),('J','The church that sent Barnabas','Jerusalem (v. 22)','#e8e8e0'),('T','Where Barnabas goes to seek Saul','Tarsus (v. 25)','#b07be0')],
  moves=[
   dict(id='m1',title='The scattering',strip='Believers scattered after “the persecution that arose about Stephen” (v. 19)',ref='Acts 11:19',vv='v. 19',
    change='Persecution scatters believers, and they travel as far as Phenice, Cyprus and Antioch, speaking the word to none but Jews.',
    places=[('a11-phenice','a place the scattered believers travelled as far as'),('a11-cyprus','a place the scattered believers travelled as far as'),('a11-antioch','a place the scattered believers travelled as far as')],
    silent=['The verse names three places and gives no route or order among them.','It names no place for the persecution, so no marker shows where the scattering began.']),
   dict(id='m2',title='Preaching at Antioch',strip='Men of Cyprus and Cyrene speak to the Grecians; a great number believe (vv. 20–21)',ref='Acts 11:20–21',vv='vv. 20–21',
    change='Some of the scattered, “men of Cyprus and Cyrene,” come to Antioch and speak to the Grecians, preaching the Lord Jesus. Verse 19 says the word went to none but Jews; verse 20 says these men spoke to the Grecians. A great number believe.',
    places=[('a11-antioch','where the men speak to the Grecians and a great number believe'),('a11-cyprus','named as where some of the men were from'),('a11-cyrene','named as where some of the men were from; no event is described there')],
    silent=['The passage does not say where these men had preached before they came to Antioch, or when they left Cyprus or Cyrene.','It does not say more about who the Grecians were.']),
   dict(id='m3',title='Barnabas sent',strip='The church in Jerusalem sends him as far as Antioch; he sees the grace of God (vv. 22–24)',ref='Acts 11:22–24',vv='vv. 22–24',
    change='Tidings reach the church in Jerusalem, and the church sends Barnabas as far as Antioch. He sees the grace of God, is glad, exhorts them all, and much people is added to the Lord.',
    places=[('a11-jerusalem','where the church hears the tidings and sends Barnabas'),('a11-antioch','where Barnabas is sent, sees the grace of God and exhorts them')],
    silent=['The passage does not say how Barnabas travelled or how long it took.','It does not say how long the news took to reach the church.']),
   dict(id='m4',title='Saul sought; a whole year',strip='Barnabas goes to Tarsus to seek Saul and brings him to Antioch; a year with the church (vv. 25–26)',ref='Acts 11:25–26',vv='vv. 25–26',
    change='Barnabas goes to Tarsus to seek Saul, and when he has found him he brings him to Antioch. For a whole year they assemble with the church and teach much people, and the disciples are called Christians first in Antioch.',
    places=[('a11-tarsus','where Barnabas goes to seek Saul'),('a11-antioch','where Barnabas brings Saul, and where the year and the name Christians are recorded')],
    silent=['The passage does not say where Saul was found.','It gives no calendar date for the year, and no route between Antioch and Tarsus.'])],
  intro="Acts 11:19–26 names six places. Each plays a different part in the passage: some are places the scattered believers reached, some are where men were from, one is where a church sent out Barnabas, and one is where Barnabas goes to seek Saul. This map shows what the passage says about each place. It draws no route among them, because the passage gives none.",
  silent=["Acts 11:19–26 does not give a complete route among the places it names, so the map draws no route and no line between places.","The map does not infer the order in which the named places were reached. The believers “travelled as far as Phenice, and Cyprus, and Antioch,” and the verse gives no order among the three.","Distance on the map is orientation, not a travel claim. How far apart two places lie says nothing about whether, when or how anyone went between them.","A place a person came from is not automatically a place where something in the passage happens. Verse 20 names Cyprus and Cyrene as where some of the men were from, and the passage describes no event at Cyrene.","Phenice and Cyprus are named as regions, and no city is named in either. Their markers are the map’s placements and do not identify a city.","Where the text gives no precise site, the map’s placement adds no precision that Scripture does not give. A place tagged Named is named in the text; that does not mean its exact ancient site is fixed.","The passage gives no calendar date for the scattering, for the sending of Barnabas or for the whole year at Antioch, and the map adds none.","Modern names, where shown, are orientation aids and not claims about exact ancient sites. The map shows no modern borders, and it does not label the land of Israel or the West Bank by country."])
M(id='churches',group='The Seven Churches',tab='The Seven Churches',title='The Seven Churches of Asia',sub='Patmos and the seven cities of Revelation 2–3',
  bbox=(36.95,39.55,25.85,29.85),start='whole',vorder=['north','whole'],lt=True,
  views={'whole':('The seven cities',(36.95,39.55,25.85,29.85)),'north':('Pergamos, Thyatira, Sardis',(38.20,39.40,26.60,28.80))},
  phases=[('P','Patmos','Revelation 1','#e8e8e0'),('S','The Seven Churches','Revelation 2–3','#d4af37')],
  when=[('Revelation 1','Patmos and the command to write (vv. 9–11)',['c-patmos']),('Revelation 2–3','The seven churches, in the order of Revelation 1:11',['c-ephesus'])],
  intro="Revelation 1 sets John on the island of Patmos, where he is told to write what he sees and send it to seven churches in Asia. Revelation 2–3 gives the letters, in the order Revelation 1:11 names the churches. This map keeps the two apart: Patmos is the setting, and the seven churches are the numbered seven. It draws no route from Patmos to the mainland, because Revelation does not give one.",
  silent=["The map reports where each church stood and what its letter says. It does not decide what the seven churches stand for or symbolize; the Digital Studies on the seven churches (Studies 26 and 60) treat that question.","The atlas does not impose a seven-church-age system or any other scheme that turns the seven letters into periods. The numbers 1 to 7 follow the order of Revelation 1:11 and are not periods or dates.","Revelation itself gives no modern publication date. Where a date is given elsewhere, it is an external, commonly proposed dating and not something the text states, and this map shows none.","Placing a city on the map does not explain a figurative phrase in its letter. The letters name “Satan’s seat,” an open door, “lukewarm” and other images; the map reports that the letter says them and does not decide from geography what they refer to.","The lines between the churches show the order Revelation 1:11 gives. They are not ancient roads, and the map gives no distances, travel times or days’ journeys.","Patmos is the setting of Revelation 1 and is not the first of the seven churches. Revelation does not say that John travelled from Patmos to any church, and the map draws no line from Patmos.","A place tagged Named is named in the text. That does not fix its exact ancient site, and each marker is the map’s placement.","Each letter is addressed to “the angel of the church.” The map reports the address and does not decide who or what the angel is.","Modern names are orientation aids and not claims about exact ancient sites. Modern political borders are not biblical boundaries, and the map draws none."])

S=[]
def s(*a): S.append(a)

# ---- LANDS ----
s('l-canaan','L','Canaan: the land of promise','Jerusalem region',31.78,35.22,'C',["Genesis 12:1–7"],
 "The LORD tells Abram to go “unto a land that I will shew thee.” Abram comes into the land of Canaan, and at Sichem the LORD says, “Unto thy seed will I give this land.” Every power on this map is measured against that land.",
 ["Genesis 12 names the land, not Jerusalem; the marker is a reference point."])
s('l-egypt','E','Egypt, the land of the Nile','Egypt (Nile Delta)',30.60,31.15,'C',["Genesis 12:10","Genesis 41:41–43","Exodus 1:8–14","Exodus 3:10–11","Exodus 12:41"],
 "Abram goes down into Egypt in a famine. Pharaoh makes Joseph ruler “over all the land of Egypt.” Later “there arose up a new king over Egypt, which knew not Joseph,” and the Egyptians “made their lives bitter with hard bondage.” The LORD sends Moses to Pharaoh to bring Israel out, and “all the hosts of the LORD went out from the land of Egypt.”",
 ["The map marks the delta as a placement; Exodus 1 names the store cities Pithom and Raamses, not one capital."])
s('l-assyria','A','Nineveh: Assyria','Mosul, Iraq',36.36,43.15,'S',["Jonah 1:1–2","2 Kings 14:23–25","2 Kings 17:1–6","2 Kings 18:13"],
 "The LORD sends Jonah to “Nineveh, that great city.” In the days of Hoshea, Shalmaneser king of Assyria comes up against him, and the king of Assyria takes Samaria and “carried Israel away into Assyria.” Later Sennacherib king of Assyria comes up against “all the fenced cities of Judah.”",
 ["The passages are set side by side; the map does not say how long the interval between Jonah’s mission and the taking of Samaria is, and the book of Jonah gives no date for his journey.","2 Kings 17:6 says the king of Assyria took Samaria; it does not name him there."])
s('l-babylon','B','Babylon','Near Hillah, Iraq',32.54,44.42,'S',["2 Kings 25:8–11","Daniel 1:1–6","Ezekiel 1:1–3","Jeremiah 29:1–4"],
 "Nebuchadnezzar king of Babylon comes to Jerusalem, and part of the vessels of the house of God are carried into the land of Shinar. Later Nebuzaradan, captain of the guard, “burnt the house of the LORD, and the king’s house.” Daniel is among the children of Judah brought to Babylon, Ezekiel is “among the captives by the river of Chebar,” and Jeremiah writes to those “whom Nebuchadnezzar had carried away captive from Jerusalem to Babylon.”",
 ["Daniel 1:1 and 2 Kings 25 describe Babylonian actions against Jerusalem at different points. The map follows the passages without attempting to harmonize their chronology.","Ezekiel 1:3 puts the river Chebar “in the land of the Chaldeans”; the map does not mark its site."])
s('l-persia','P','Shushan: Persia','Susa, Iran',32.19,48.25,'S',["Ezra 1:1–3","Ezra 7:1–6","Esther 1:1–2","Esther 2:17","Nehemiah 1:1"],
 "Cyrus king of Persia says the LORD “hath charged me to build him an house at Jerusalem,” and invites the people to go up. Ahasuerus sits on his throne “in Shushan the palace,” and Esther is made queen. Ezra, “a ready scribe,” goes up from Babylon in the reign of Artaxerxes king of Persia, and Nehemiah’s words begin “in Shushan the palace.”",
 ["Ezra 1 and Esther 1 name two Persian kings; the map does not set the order of the reigns beyond the text.","Shushan is one city in the Persian lands; the marker is not the extent of Persia."])
s('l-greece','G','Grecia','Greece',38.20,22.80,'C',["Daniel 8:1","Daniel 8:20–21","Acts 17:16–22","Acts 20:2"],
 "Daniel sees a vision “in the third year of the reign of king Belshazzar,” and is told that the ram with two horns is “the kings of Media and Persia” and that “the rough goat is the king of Grecia.” In Acts, Paul speaks to the “men of Athens,” and later “he came into Greece.”",
 ["Daniel 8 names a king and a land, not a city; the marker is a placement in Greece.","Daniel 8:21 does not name the king of Grecia, and the map does not name him either.","Daniel 8:1 dates the vision, not the Greek power itself."])
s('l-rome','R','Rome','Rome, Italy',41.90,12.50,'S',["Luke 2:1","Luke 3:1","John 11:47–48","Acts 25:11","Acts 28:14–16"],
 "A decree goes out from Caesar Augustus “that all the world should be taxed.” In the fifteenth year of Tiberius Caesar, Pontius Pilate is “governor of Judaea.” In John the chief priests fear that “the Romans shall come.” In Acts, Paul says, “I appeal unto Caesar,” and “we came to Rome.”",
 ["The map shows Rome as the city the New Testament names; it does not trace the empire’s extent.","Luke 3:1 names the governor of Judaea; the passages do not set out how Rome governed every land on this map."])

# Map 1 information cards. Fields: name, where, when, persons, places (places and events), why.
# Where and When are the map's orientation; What Happened is the stop's text above; every person is checked against the stop's passages by chk.py.
CARDS={
'l-canaan':dict(name='The Land',
 where='At the eastern end of the Mediterranean Sea, between Egypt to the south-west and Mesopotamia to the north-east. The marker is a reference point near Jerusalem.',
 when='From Genesis 12, where the LORD tells Abram to leave his country for a land He will show him.',
 persons=['Abram','Sarai','Lot'],places=['Canaan','Sichem'],
 why='Every power on this map is read in relation to this land. Start here, then follow the powers around it.'),
'l-egypt':dict(name='Egypt',
 where='South-west of the Land, along the Nile and its delta. Egypt is a land, not one city; the marker is a placement in the delta.',
 when='Genesis 12 to Exodus 12: Abram’s visit in a famine, Joseph’s rule, Israel’s bondage and the going out. The map gives no calendar dates.',
 persons=['Abram','Joseph','Pharaoh','Moses'],places=['The famine','the bondage','the Exodus'],
 why='Egypt is the setting of Joseph’s rule, Israel’s bondage and the going out in Genesis and Exodus.'),
'l-assyria':dict(name='Assyria',
 where='Far to the north-east of the Land, in northern Mesopotamia. The marker is Nineveh, a city the text names.',
 when='About the eighth century BC. 2 Kings 14:25 names Jonah the prophet in the reign of Jeroboam the son of Joash, and 2 Kings 17:6 dates the taking of Samaria to the ninth year of Hoshea.',
 persons=['Jonah','Hoshea','Shalmaneser','Hezekiah','Sennacherib'],places=['Nineveh','Samaria and the kingdom of Israel','the carrying away into Assyria'],
 why='Assyria is the power the text names in the taking of Samaria and the carrying away of Israel, and Nineveh is the city to which Jonah is sent.'),
'l-babylon':dict(name='Babylon',
 where='East of the Land across the desert, in southern Mesopotamia. The marker is Babylon, a city the text names.',
 when='About the late seventh to early sixth century BC (the strip gives 605–586 BC). Daniel 1:1 and 2 Kings 25 describe Babylonian actions against Jerusalem at different points. The map follows the passages without attempting to harmonize their chronology.',
 persons=['Nebuchadnezzar','Nebuzaradan','Daniel','Ezekiel','Jeremiah'],places=['The burning of the house of the LORD','the captivity','the river Chebar'],
 why='Babylon is the power the text names in the burning of the house of the LORD and the carrying away of Judah, and the land where Daniel and Ezekiel are found.'),
'l-persia':dict(name='Persia',
 where='East of Babylon and far east of the Land. The marker is Shushan, a city the text names; it is not the extent of Persia.',
 when='About the sixth to fourth centuries BC. Ezra 1:1 places Cyrus’s decree in his first year; Esther 1:1 names Ahasuerus; Ezra 7:1 names Artaxerxes.',
 persons=['Cyrus','Ahasuerus','Esther','Ezra','Nehemiah','Artaxerxes'],places=['Shushan the palace','Cyrus’s proclamation','the going up to Jerusalem'],
 why='Persia is the power under which the decree to build the house of the LORD at Jerusalem goes out, and Shushan is the setting of Esther and of the opening of Nehemiah.'),
'l-greece':dict(name='Greece',
 where='West of the Land, across the Mediterranean Sea. The text names a land and a king, not a city; the marker is a placement in Greece.',
 when='About the fourth century BC for the Greek power. Daniel 8:1 dates the vision to Belshazzar’s third year, not the Greek power itself; Greece appears again in Acts.',
 persons=['Daniel','Paul'],places=['Media and Persia','Athens'],
 why='Greece enters the text as a named power in Daniel 8 and as a land Paul visits in Acts. The map keeps the two uses apart.'),
'l-rome':dict(name='Rome',
 where='West of the Land, across the Mediterranean Sea, in Italy. The marker is the city of Rome, which the New Testament names.',
 when='The Gospels and Acts. Luke 2:1 names Caesar Augustus, Luke 3:1 names Tiberius Caesar and Pontius Pilate, and Acts ends with Paul at Rome. The map gives no calendar dates.',
 persons=['Caesar Augustus','Tiberius Caesar','Pontius Pilate','Paul'],places=['The decree of Luke 2:1','Paul’s appeal to Caesar','Paul’s arrival at Rome'],
 why='Rome is the ruling power over the Land in the Gospels and Acts, and Acts ends with Paul at Rome. The map does not trace the empire’s extent.'),
}

# ---- ROUTES ----
s('r-rameses','X','Rameses','Qantir, Egypt',30.80,31.83,'I',["Exodus 12:37–42"],
 "On the night of the Passover Israel is driven out, and “the children of Israel journeyed from Rameses to Succoth.” The people are counted at “about six hundred thousand on foot that were men, beside children.”",
 ["The site of Rameses is disputed, and so is the date of the exodus; the marker is a proposed placement."])
s('r-succoth','X','Succoth and Etham','Tell el-Maskhuta, Egypt',30.55,32.10,'I',["Exodus 13:17–22"],
 "God does not lead them by the way of the Philistines but “about, through the way of the wilderness of the Red sea.” They encamp in Etham, “in the edge of the wilderness,” and a pillar of cloud by day and of fire by night leads them.",
 ["The text names Succoth and Etham without giving their sites."])
s('r-redsea','X','The crossing of the sea','Egypt, near the Suez isthmus',30.30,32.45,'I',["Exodus 14:1–31"],
 "Israel is told to encamp “between Migdol and the sea.” The LORD “caused the sea to go back by a strong east wind all that night, and made the sea dry land,” and Israel passes over while the Egyptians are drowned.",
 ["The text does not locate the crossing; proposals range from the northern Gulf of Suez to the lakes of the isthmus, and the marker is one of them."])
s('r-marah','W','Marah','Near the Gulf of Suez, Egypt',29.55,32.85,'I',["Exodus 15:22–25"],
 "After three days in the wilderness of Shur they cannot drink “of the waters of Marah, for they were bitter.” The LORD shows Moses a tree, and when he casts it into the waters, “the waters were made sweet.”",
 ["The site of Marah is not fixed; the marker is a traditional placement."])
s('r-elim','W','Elim','Sinai, Egypt',29.10,33.05,'I',["Exodus 15:27"],
 "At Elim there are “twelve wells of water and threescore and ten palm trees,” and Israel encamps there by the waters.",
 ["Elim is named once and placed here only as a proposed site."])
s('r-rephidim','W','Rephidim','Wadi Feiran region, Egypt',28.65,33.55,'I',["Exodus 17:1–13"],
 "There is no water, and Moses strikes the rock at Horeb. Amalek comes and fights, and “when Moses held up his hand, that Israel prevailed.”",
 ["Rephidim’s site is not fixed; the text places the rock “in Horeb” without giving a location."])
s('r-sinai','W','Mount Sinai','Sinai, Egypt (traditional site)',28.54,33.97,'I',["Exodus 19:1–6","Galatians 4:25"],
 "In the third month they come into the wilderness of Sinai and encamp before the mount. The LORD says, “ye shall be unto me a kingdom of priests, and an holy nation.”",
 ["The mountain’s site is not fixed by the text; Galatians 4:25 speaks of “mount Sinai in Arabia,” and traditions differ."])
s('r-kadesh','W','Kadesh','Ain Qudeirat, Sinai/Negev border',30.69,34.42,'I',["Numbers 13:25–33","Numbers 14:33–35","Numbers 20:1"],
 "Twelve spies go out from the “wilderness of Paran, to Kadesh.” The people refuse to enter, and the LORD says your children “shall wander in the wilderness forty years.” Later “the people abode in Kadesh.”",
 ["Kadesh is named repeatedly; the site is proposed, and the map’s marker is one proposal."])
s('r-hor','W','Mount Hor','Jebel Harun, near Petra, Jordan',30.32,35.40,'I',["Numbers 20:14–29"],
 "Edom refuses Israel passage: “Thou shalt not pass by me.” At Mount Hor Aaron’s garments are put on Eleazar, and “Aaron died there in the top of the mount.”",
 ["Mount Hor is named “by the coast of the land of Edom”; the map’s site is the traditional one."])
s('r-heshbon','T','Heshbon','Tell Hesban, Jordan',31.80,35.80,'S',["Numbers 21:21–31"],
 "Sihon king of the Amorites will not let Israel pass, and Israel smites him. “Israel dwelt in all the cities of the Amorites, in Heshbon, and in all the villages thereof.”",
 ["The text names Heshbon as Sihon’s city; the modern site is the usual identification."])
s('r-nebo','T','Mount Nebo','Mount Nebo, Jordan',31.77,35.72,'S',["Deuteronomy 34:1–5"],
 "Moses goes up from the plains of Moab to Mount Nebo, and the LORD shows him the land. “I have caused thee to see it with thine eyes, but thou shalt not go over thither.” “So Moses the servant of the LORD died there.”",
 ["Mount Nebo is named; the modern identification is traditional."])
s('r-gilgal','C','Gilgal and the Jordan','Near Jericho, West Bank',31.87,35.48,'I',["Joshua 3:14–17","Joshua 4:19–24"],
 "The priests bearing the ark stand “firm on dry ground in the midst of Jordan,” and all Israel passes over. “The people came up out of Jordan on the tenth day of the first month, and encamped in Gilgal, in the east border of Jericho.”",
 ["Gilgal is named “in the east border of Jericho”; its exact site is not fixed."])
s('r-jericho','C','Jericho','Jericho, West Bank',31.87,35.44,'S',["Joshua 6:1–20"],
 "For seven days the priests bear trumpets and the people compass the city. At the shout “the wall fell down flat,” and the people take the city.",
 ["The text gives the manner of the taking, not a date."])
s('r-ai','C','Ai','Near Bethel, West Bank',31.92,35.26,'I',["Joshua 7:1–5","Joshua 8:1–29"],
 "Israel is smitten before Ai because of Achan’s sin, then takes it by an ambush. The text places Ai “beside Bethaven, on the east side of Bethel.”",
 ["Ai’s site is debated; the marker is one proposal near Bethel."])
s('r-gibeon','C','Gibeon and Ajalon','El-Jib, West Bank',31.85,35.18,'S',["Joshua 10:1–14"],
 "Five kings of the Amorites attack Gibeon. Joshua says, “Sun, stand thou still upon Gibeon; and thou, Moon, in the valley of Ajalon.”",
 ["Gibeon is named and its modern site is well attested; the valley of Ajalon lies to the west and is not marked separately."])
s('r-hazor','C','Hazor','Tel Hazor, Israel',33.02,35.57,'S',["Joshua 11:1–11"],
 "Jabin king of Hazor gathers the northern kings, and Joshua defeats them at the waters of Merom. “Hazor beforetime was the head of all those kingdoms,” and Joshua “burnt Hazor with fire.”",
 ["The text names Hazor as head of those kingdoms; the map does not date the conquest."])
s('r-shechem','C','Shechem','Nablus, West Bank',32.21,35.28,'S',["Joshua 24:1–26"],
 "Joshua gathers the tribes to Shechem, and says, “choose you this day whom ye will serve.” “So Joshua made a covenant with the people that day, and set them a statute and an ordinance in Shechem.”",
 ["Shechem lay between Ebal and Gerizim (Joshua 8:30–35); the map shows the town."])

# ---- DAVID ----
s('d-bethlehem','A','Bethlehem: the anointing','Bethlehem, West Bank',31.70,35.20,'S',["1 Samuel 16:1–13"],
 "Samuel goes to Bethlehem and, of Jesse’s sons, anoints the youngest, who is keeping the sheep. “The LORD said, Arise, anoint him: for this is he,” and “the Spirit of the LORD came upon David from that day forward.”",
 ["The text does not say how old David was."])
s('d-elah','A','The Valley of Elah','Near Khirbet Qeiyafa, Israel',31.69,34.97,'S',["1 Samuel 17:1–11","1 Samuel 17:32–51"],
 "The Philistines gather at Shochoh and pitch “in Ephesdammim,” and Israel is set in the valley of Elah. David prevails “over the Philistine with a sling and with a stone.”",
 ["The valley is named; the exact spot of the fight is not."])
s('d-gibeah','B','Gibeah: Saul’s house','Tell el-Ful, Jerusalem area',31.83,35.23,'C',["1 Samuel 18:6–11","1 Samuel 22:6"],
 "The women sing of David’s ten thousands, and “Saul eyed David from that day and forward.” Saul casts a javelin at him in the house, and “David avoided out of his presence twice.” Saul abode in Gibeah.",
 ["The javelin scene is set in Saul’s house; 1 Samuel 22:6 names Gibeah as his dwelling, and the map joins the two."])
s('d-nob','B','Nob','Mount Scopus area, Jerusalem',31.80,35.25,'I',["1 Samuel 21:1–9","1 Samuel 22:9–19"],
 "David comes to Ahimelech the priest at Nob and takes the shewbread and Goliath’s sword. Doeg the Edomite later tells Saul, and slays the priests of Nob.",
 ["Nob’s site is not fixed; the marker is a proposed placement near Jerusalem."])
s('d-gath','B','Gath','Tell es-Safi, Israel',31.70,34.84,'S',["1 Samuel 21:10–15"],
 "David flees to Achish king of Gath and, in fear, “changed his behaviour before them, and feigned himself mad in their hands.”",
 ["Gath is named; the site is the usual identification."])
s('d-adullam','B','The cave of Adullam','Near Beit Guvrin, Israel',31.65,34.99,'I',["1 Samuel 22:1–2"],
 "David escapes to the cave of Adullam. “Every one that was in distress, and every one that was in debt, and every one that was discontented, gathered themselves unto him,” and he becomes a captain over about four hundred men.",
 ["Adullam is named as a city and a cave; the cave’s site is not fixed."])
s('d-engedi','B','En-gedi','Ein Gedi, Israel',31.46,35.39,'S',["1 Samuel 23:29","1 Samuel 24:1–7"],
 "Saul goes into a cave at En-gedi, and David cuts off the skirt of his robe. “The LORD forbid that I should do this thing unto my master, the LORD’S anointed.”",
 ["En-gedi is named; the cave is not."])
s('d-ziklag','B','Ziklag','Tell Halif area, Israel',31.38,34.85,'I',["1 Samuel 27:5–7","1 Samuel 30:1–6","2 Samuel 1:1–4"],
 "Achish gives David Ziklag, and David dwells “a full year and four months” there. When the Amalekites burn it, “David encouraged himself in the LORD his God.”",
 ["Ziklag’s site is not fixed; the marker is a proposed placement."])
s('d-hebron','C','Hebron','Hebron, West Bank',31.53,35.10,'S',["2 Samuel 2:1–4","2 Samuel 5:1–5"],
 "Judah anoints David king at Hebron, and he reigns “seven years and six months.” Then “all the elders of Israel came to the king to Hebron,” and anoint him king over Israel.",
 ["The text gives the length of the Hebron reign, not the dates."])
s('d-jerusalem','C','Jerusalem: the city of David','Jerusalem',31.78,35.23,'S',["2 Samuel 5:5–10","2 Samuel 6:12–15"],
 "David takes “the strong hold of Zion: the same is the city of David,” and brings up the ark with shouting.",
 ["The text names Zion as the stronghold the city was taken from; the map shows Jerusalem, not the exact hill."])

# ---- SAMSON ----
s('sm-zorah','A','Zorah','Tzora, Israel',31.76,34.97,'S',["Judges 13:1–5","Judges 13:24–25"],
 "The children of Israel are delivered into the hand of the Philistines forty years. The angel tells Manoah’s wife “thou shalt conceive, and bear a son,” and the child “shall be a Nazarite unto God from the womb.” “The Spirit of the LORD began to move him at times in the camp of Dan between Zorah and Eshtaol.”",
 ["The map marks Zorah only; Eshtaol lies close by and is not marked separately."])
s('sm-timnath','A','Timnath','Tel Batash, Israel',31.78,34.91,'S',["Judges 14:1–9","Judges 14:10–20"],
 "Samson sees a woman of the Philistines at Timnath and asks his father and mother to get her for him. A young lion roars against him, and “the Spirit of the LORD came mightily upon him.” At the feast he puts a riddle to the thirty companions.",
 ["The text names the town Timnath; the modern site is the usual identification."])
s('sm-ashkelon','A','Ashkelon','Ashkelon, Israel',31.66,34.56,'S',["Judges 14:19"],
 "“He went down to Ashkelon, and slew thirty men of them,” and took their spoil.",
 ["Ashkelon is named; the account says nothing more of the place."])
s('sm-etam','A','Etam and Lehi','Judean foothills, West Bank (placement)',31.70,35.05,'I',["Judges 15:1–20"],
 "He burns the Philistines’ corn with foxes and firebrands. Men of Judah bind him at “the top of the rock Etam.” At Lehi “a new jawbone of an ass” is in his hand, and he slays a thousand men. God clave a hollow place, and water came out.",
 ["Neither Etam nor Lehi has a fixed site; the marker is a placement in Judah’s foothills."])
s('sm-gaza1','B','Gaza: the gates','Gaza, Gaza Strip',31.50,34.46,'S',["Judges 16:1–3"],
 "He goes to Gaza, where the Gazites wait for him “all night in the gate of the city.” At midnight he takes “the doors of the gate of the city,” and carries them “up to the top of an hill that is before Hebron.”",
 ["The hill is described only as before Hebron."])
s('sm-sorek','B','The valley of Sorek','Nahal Sorek, Israel',31.76,34.95,'I',["Judges 16:4–20"],
 "He loves Delilah “in the valley of Sorek,” and the lords of the Philistines promise her “eleven hundred pieces of silver” each. Three times his answer fails. Pressed daily, he “told her all his heart,” and “the LORD was departed from him.”",
 ["The valley of Sorek is named; the map’s marker is a placement along it."])
s('sm-gaza2','B','Gaza: the temple of Dagon','Gaza, Gaza Strip',31.50,34.46,'S',["Judges 16:21–31"],
 "The Philistines put out his eyes and bring him down to Gaza. In Dagon’s house he prays, bows the pillars, and “the dead which he slew at his death were more than they which he slew in his life.” He had judged Israel twenty years.",
 ["Judges 16 speaks of a great sacrifice to Dagon and of “the house” where the lords were gathered. It does not give the building’s site."])

# ---- RUTH ----
s('ru-moab','A','The country of Moab','Plateau east of the Dead Sea, Jordan',31.50,35.78,'C',["Ruth 1:1–5"],
 "In the days when the judges ruled, a famine sends a man of Bethlehemjudah “to sojourn in the country of Moab.” His sons take wives of Moab, and he and his sons die there.",
 ["The text names “the country of Moab”; the map’s marker is a placement."])
s('ru-road','B','The road back','Dead Sea region (placement)',31.62,35.45,'C',["Ruth 1:6–22"],
 "Naomi hears that “the LORD had visited his people in giving them bread,” and sets out. Ruth says, “thy people shall be my people, and thy God my God.” “They two went until they came to Bethlehem.”",
 ["The text names no stops on the road."])
s('ru-fields','C','Bethlehem: the barley harvest','Bethlehem, West Bank',31.70,35.20,'S',["Ruth 2:1–23"],
 "Ruth gleans after the reapers, and “her hap was to light on a part of the field belonging unto Boaz.” Boaz tells his young men to leave handfuls for her.",
 ["The text does not locate the field beyond Bethlehem; the map uses one marker for Bethlehem."])
s('ru-floor','C','The threshing floor','Bethlehem, West Bank',31.70,35.20,'I',["Ruth 3:1–18"],
 "Naomi sends Ruth to Boaz while he “winnoweth barley to night in the threshingfloor.” Ruth asks him to spread his skirt over her, “for thou art a near kinsman.”",
 ["The threshing floor is not located beyond the town."])
s('ru-gate','C','The gate of Bethlehem','Bethlehem, West Bank',31.70,35.20,'S',["Ruth 4:1–17"],
 "Boaz sits in the gate with ten elders. The nearer kinsman declines, and the people say, “We are witnesses.” Obed is born and is “the father of Jesse, the father of David.”",
 ["The text says nothing of what happens to the nearer kinsman afterward. It does not place the birth of Obed or the women’s words to Naomi at the gate."])

# ---- ELIJAH ----
s('e-tishbe','A','Tishbe in Gilead','Gilead, Jordan (placement)',32.42,35.80,'I',["1 Kings 16:29–33","1 Kings 17:1"],
 "Ahab, son of Omri, does more evil than all before him and marries Jezebel. “Elijah the Tishbite, who was of the inhabitants of Gilead,” says to him, “there shall not be dew nor rain these years, but according to my word.”",
 ["The text calls Elijah “the Tishbite” and says he was “of the inhabitants of Gilead.” It names no town for his home; the marker is a placement in Gilead."])
s('e-cherith','A','The brook Cherith','East of the Jordan (placement)',32.10,35.65,'I',["1 Kings 17:2–7"],
 "The LORD sends him “by the brook Cherith, that is before Jordan.” “The ravens brought him bread and flesh in the morning,” and the brook dries up “because there had been no rain in the land.”",
 ["The text says the brook is “before Jordan” and gives no site; the marker is a placement."])
s('e-zarephath','A','Zarephath','Sarafand, Lebanon',33.46,35.29,'S',["1 Kings 17:8–24"],
 "Elijah goes to Zarephath, which “belongeth to Zidon,” where a widow feeds him. “The barrel of meal shall not waste, neither shall the cruse of oil fail,” and her son is revived: “the soul of the child came into him again.”",
 ["The text places Zarephath in the land of Zidon, outside Israel."])
s('e-carmel','A','Mount Carmel','Mount Carmel, Israel',32.72,35.04,'S',["1 Kings 18:17–46"],
 "Elijah calls the people to choose: “How long halt ye between two opinions?” “The fire of the LORD fell,” and the people say, “The LORD, he is the God.” After the drought, a cloud rises out of the sea.",
 ["The text names Carmel; the exact spot of the altar is not named."])
s('e-jezreel','A','Jezreel: the entrance of Jezreel','Zerin, West Bank',32.56,35.33,'S',["1 Kings 18:45–46"],
 "The heaven is “black with clouds and wind,” and there is “a great rain.” Ahab rides to Jezreel, and “the hand of the LORD was on Elijah; and he girded up his loins, and ran before Ahab to the entrance of Jezreel.”",
 ["The passage names the entrance of Jezreel and does not say where it lay."])
s('e-beersheba','B','Beersheba','Beersheba, Israel',31.25,34.79,'S',["1 Kings 19:1–4"],
 "Jezebel threatens his life, and Elijah “went for his life,” and “came to Beersheba, which belongeth to Judah,” where he leaves his servant. He goes a day’s journey into the wilderness and prays, “It is enough; now, O LORD, take away my life.”",
 ["The text puts the prayer a day’s journey into the wilderness, not at Beersheba, and names no place for the juniper tree."])
s('e-horeb','B','Horeb, the mount of God','Sinai, Egypt (traditional placement)',28.54,33.97,'S',["1 Kings 19:5–18"],
 "He goes forty days and nights to Horeb, “the mount of God.” The LORD is not in the wind, the earthquake or the fire, but in “a still small voice,” and says, “Yet I have left me seven thousand in Israel.”",
 ["Horeb is named; the map places it at the traditional Sinai site without claiming the text locates it."])
s('e-abel','C','Abel-meholah','Jordan valley (placement)',32.42,35.52,'I',["1 Kings 19:16","1 Kings 19:19–21"],
 "Elijah finds Elisha “plowing with twelve yoke of oxen” and “cast his mantle upon him.” Elisha kills the oxen and follows him.",
 ["The text names Abelmeholah as Elisha’s town and does not say where he was plowing; the marker is a placement.","The passage does not record that Elijah anointed Elisha."])
s('e-jezreel2','C','Jezreel: Naboth’s vineyard','Zerin, West Bank',32.56,35.33,'S',["1 Kings 21:1–19"],
 "Naboth the Jezreelite refuses to sell his vineyard, “hard by the palace of Ahab.” Jezebel writes letters in Ahab’s name, and Naboth is stoned. The LORD sends Elijah to meet Ahab “in the vineyard of Naboth.”",
 ["1 Kings 21 follows the events of 1 Kings 19–20 in the text, and the passage gives no interval between them.","The passage places the vineyard “hard by the palace of Ahab” and gives no site."])
s('e-bethel','C','Bethel: the sons of the prophets','Beitin, West Bank',31.94,35.22,'S',["2 Kings 2:1–3"],
 "Elijah and Elisha go down from Gilgal to Bethel. Elisha says, “I will not leave thee,” and the sons of the prophets at Bethel ask him, “knowest thou that the LORD will take away thy master from thy head to day?”",
 ["The passage does not say how the sons of the prophets knew."])
s('e-jericho','C','Jericho: the sons of the prophets','Jericho, West Bank',31.87,35.44,'S',["2 Kings 2:4–5"],
 "Elijah tells Elisha to tarry, and Elisha will not leave him. At Jericho the sons of the prophets ask him the same question, and he answers, “Yea, I know it; hold ye your peace.”",
 ["The passage does not say how long they stayed at Jericho."])
s('e-jordan','C','The Jordan: Elijah taken up','Jordan valley, near Jericho',31.84,35.55,'I',["2 Kings 2:6–14"],
 "Elijah smites the waters, “they were divided hither and thither, so that they two went over on dry ground.” “There appeared a chariot of fire, and horses of fire,” and Elijah goes up by a whirlwind. Elisha takes up the mantle and asks, “Where is the LORD God of Elijah?”",
 ["The text says they “stood by Jordan” and does not fix the point along the river; the marker is a placement near Jericho."])
s('e-jericho2','D','Jericho: the spring healed','Jericho, West Bank',31.87,35.44,'S',["2 Kings 2:15–22"],
 "The sons of the prophets say, “The spirit of Elijah doth rest on Elisha.” The men of the city tell him “the water is naught, and the ground barren,” and he heals the spring: “I have healed these waters; there shall not be from thence any more death or barren land.”",
 ["The passage speaks of “the spring of the waters” and gives it no name and no site."])
s('e-bethel2','D','Bethel: the children and the bears','Beitin, West Bank',31.94,35.22,'S',["2 Kings 2:23–24"],
 "Elisha goes up from Jericho “unto Bethel.” Little children come out of the city and mock him; he curses them “in the name of the LORD,” and two she bears come out of the wood and tear forty and two children.",
 ["The passage gives the children’s words and Elisha’s curse and gives no reason beyond what is written."])
s('e-shunem','D','Shunem','Solem, Israel',32.60,35.32,'S',["2 Kings 4:8–37"],
 "“A great woman” and her husband make Elisha a little chamber. A son is born to her, and when he is grown he cries in the field, “My head, my head,” and dies on her knees. Elisha stretches himself on the child, “and the flesh of the child waxed warm,” and the child opens his eyes.",
 ["The woman’s house is at Shunem, and she goes to Elisha “to mount Carmel”; the passage gives no distance between the two."])
s('e-dothan','D','Dothan','Tel Dothan, West Bank',32.41,35.25,'S',["2 Kings 6:8–23"],
 "Syrian forces surround Dothan. Elisha says, “Fear not: for they that be with us are more than they that be with them,” and the young man sees “the mountain was full of horses and chariots of fire round about Elisha.”",
 ["The text places the event at Dothan."])
s('e-samaria','D','Samaria','Sebastia, West Bank',32.28,35.19,'S',["2 Kings 6:24–33","2 Kings 7:1–20"],
 "The Syrians besiege Samaria and there is a great famine. Elisha says, “To morrow about this time shall a measure of fine flour be sold for a shekel, and two measures of barley for a shekel, in the gate of Samaria.”",
 ["The account says the siege ends by the LORD making the Syrians hear a noise; it does not date the siege."])
s('e-damascus','D','Damascus','Damascus, Syria',33.51,36.29,'S',["2 Kings 8:7–15"],
 "Elisha comes to Damascus, where “Benhadad the king of Syria was sick,” and Hazael is told what he will do to Israel: “Because I know the evil that thou wilt do unto the children of Israel.”",
 ["The passage records Elisha’s word to Hazael and does not record an anointing."])

# ---- CHURCHES ----
s('c-patmos','P','Patmos','Patmos, Greece',37.31,26.55,'S',["Revelation 1:9–11","Revelation 1:19–20"],
 "John writes that he was “in the isle that is called Patmos, for the word of God, and for the testimony of Jesus Christ,” and is told to send what he sees “unto the seven churches which are in Asia.”",
 ["The text names the island and the reason John was there; it gives no detail of his stay.","Revelation 1 does not say that John travelled from Patmos to Ephesus or to any other church, and the map draws no line from Patmos to the mainland."])
s('c-ephesus','S','Ephesus','Selçuk, Turkey',37.94,27.34,'S',["Revelation 2:1–7"],
 "The Lord knows their works, labour and patience, and that they have tried them “which say they are apostles, and are not.” He has this against them: “thou hast left thy first love.”",
 ["The letter names the Nicolaitanes and does not describe them."])
s('c-smyrna','S','Smyrna','Izmir, Turkey',38.42,27.14,'S',["Revelation 2:8–11"],
 "The Lord knows their “tribulation, and poverty, (but thou art rich),” and tells them, “Fear none of those things which thou shalt suffer.” “Be thou faithful unto death, and I will give thee a crown of life.”",
 ["The letter says they “shall have tribulation ten days” and does not say whether the number is literal."])
s('c-pergamos','S','Pergamos','Bergama, Turkey',39.12,27.18,'S',["Revelation 2:12–17"],
 "The Lord knows where they dwell, “even where Satan’s seat is,” and that Antipas “was slain among you.” He has a few things against them: some hold the doctrine of Balaam and of the Nicolaitanes.",
 ["The letter does not say what “Satan’s seat” was, and the map does not decide it from the city.","The letter says Antipas “was slain among you” and gives no more of how or when."])
s('c-thyatira','S','Thyatira','Akhisar, Turkey',38.92,27.84,'S',["Revelation 2:18–29"],
 "The Lord knows their works, charity, service, faith and patience, but has against them that they suffer “that woman Jezebel, which calleth herself a prophetess.” To him that overcometh, “I will give him the morning star.”",
 ["The letter does not name the woman beyond “Jezebel.”"])
s('c-sardis','S','Sardis','Sart, Turkey',38.49,28.04,'S',["Revelation 3:1–6"],
 "“Thou hast a name that thou livest, and art dead.” The Lord tells them to be watchful, and says, “Thou hast a few names even in Sardis which have not defiled their garments.”",
 ["The letter says “a few names” and gives no number."])
s('c-philadelphia','S','Philadelphia','Alaşehir, Turkey',38.35,28.52,'S',["Revelation 3:7–13"],
 "The Lord says, “I have set before thee an open door, and no man can shut it: for thou hast a little strength, and hast kept my word.” “Behold, I come quickly: hold that fast which thou hast.”",
 ["The letter does not say what the open door is, and the map does not decide it from the city.","The letter does not say when “the hour of temptation” comes."])
s('c-laodicea','S','Laodicea','Near Denizli, Turkey',37.84,29.11,'S',["Revelation 3:14–22"],
 "“Thou art neither cold nor hot.” “Because thou art lukewarm,” he says, “I will spue thee out of my mouth.” They say, “I am rich,” and do not know they are wretched. “Behold, I stand at the door, and knock.”",
 ["The letter says nothing of the city’s water or trade, and the map does not explain “lukewarm” from the city."])

# Modern country labels (Then and Now): names only, no borders; Israel and Palestine are left unlabelled.
# ---- THE LAND OF ISRAEL ----
s('is-dan','A','Dan','Tel Dan',33.248,35.652,'S',["Judges 18:27–29","Judges 20:1"],
 "The tribe of Dan takes the city of Laish and names it Dan, after the father of the tribe. From then on “from Dan even to Beersheba” names the whole land from north to south.",
 ["Judges 18 does not date the move of the tribe of Dan to the north."])
s('is-hazor','A','Hazor','Tel Hazor',33.017,35.568,'S',["Joshua 11:10–11"],
 "Joshua turns back and takes Hazor, which “beforetime was the head of all those kingdoms,” and burns it with fire.",
 ["The passage gives no date for the burning of Hazor."])
s('is-chinnereth','A','The sea of Chinnereth','Lake Kinneret (Sea of Galilee)',32.83,35.59,'S',["Numbers 34:11"],
 "The eastern border of the land is drawn along “the sea of Chinnereth eastward.” The Gospels call the same water the sea of Galilee.",
 ["Numbers 34 describes the border in words and does not mark every point of it."])
s('is-hermon','A','Mount Hermon','Mount Hermon (Jabal ash-Shaykh)',33.416,35.857,'S',["Deuteronomy 3:8–9"],
 "Moses names the land taken east of the Jordan “from the river of Arnon unto mount Hermon,” and records the other names the Sidonians and the Amorites gave the mountain.",
 ["The passage gives the northern limit of the land taken east of the Jordan and says nothing about the land west of it."])
s('is-tabor','A','Mount Tabor','Mount Tabor',32.687,35.39,'S',["Judges 4:6–7","Judges 4:12–14"],
 "Deborah tells Barak to “draw toward mount Tabor” with ten thousand men. Sisera is told that Barak “was gone up to mount Tabor,” and Barak goes “down from mount Tabor,” with ten thousand men after him.",
 ["The text names the mountain and gives no more of the route to the battle."])
s('is-carmel','A','Mount Carmel','Mount Carmel, near Haifa',32.74,35.04,'S',["1 Kings 18:17–20"],
 "Elijah tells Ahab to gather all Israel “unto mount Carmel,” and Ahab sends to all the children of Israel and gathers the prophets there.",
 ["The passage names the mountain and does not name the exact spot on it."])
s('is-megiddo','B','Megiddo','Tel Megiddo',32.585,35.185,'S',["Judges 5:19","2 Kings 23:29–30"],
 "Deborah’s song places the kings’ battle by “the waters of Megiddo.” Centuries later Josiah goes out against Pharaoh Necho and is slain there.",
 ["The two passages do not link the two events."])
s('is-jezreel','B','Jezreel','Zer‘in',32.557,35.325,'S',["1 Kings 21:1"],
 "Naboth the Jezreelite has a vineyard in Jezreel, “hard by the palace of Ahab king of Samaria.”",
 ["The verse says the palace was near the vineyard and does not say how far apart they were."])
s('is-gilboa','B','Mount Gilboa','Mount Gilboa',32.50,35.40,'S',["1 Samuel 31:1"],
 "The Philistines fight against Israel, and the men of Israel flee and fall down slain “in mount Gilboa.”",
 ["The verse names the mountain and does not name the exact place of the battle."])
s('is-dothan','B','Dothan','Tell Dothan, near Jenin, West Bank',32.42,35.25,'S',["Genesis 37:17–28"],
 "Joseph goes after his brothers and finds them “in Dothan,” and they sell him to the Ishmeelites.",
 ["The verse says only that the brothers had gone from Shechem to Dothan."])
s('is-samaria','B','Samaria','Sebastia, West Bank',32.277,35.19,'S',["1 Kings 16:23–24"],
 "Omri “bought the hill Samaria of Shemer for two talents of silver” and builds the city on it, naming it for Shemer.",
 ["The verse gives the price and the former owner’s name, and no date."])
s('is-shechem','B','Shechem, Ebal and Gerizim','Tell Balata, near Nablus, West Bank',32.213,35.284,'S',["Deuteronomy 11:29","Joshua 24:1"],
 "Moses commands that “the blessing upon mount Gerizim, and the curse upon mount Ebal” be set at the entrance to the land, and Joshua later gathers “all the tribes of Israel to Shechem.”",
 ["The passages name the mountains and the city and do not give the distance between them."])
s('is-shiloh','B','Shiloh','Khirbet Seilun, West Bank',32.055,35.29,'S',["Joshua 18:1"],
 "The whole congregation of Israel assembles at Shiloh and sets up “the tabernacle of the congregation there.”",
 ["The verse does not say how long the tabernacle stood at Shiloh."])
s('is-bethel','B','Bethel','Beitin, West Bank',31.93,35.24,'S',["Genesis 28:16–19"],
 "Jacob wakes from his dream and “called the name of that place Bethel,” though the city had been called Luz.",
 ["The identification of Bethel with the modern site rests on the preserved name and is not certain."])
s('is-joppa','C','Joppa','Jaffa, Tel Aviv-Yafo',32.054,34.75,'S',["Jonah 1:3"],
 "Jonah flees from the LORD and “went down to Joppa,” where he finds a ship going to Tarshish.",
 ["The verse names the port and does not say where Tarshish lay."])
s('is-gibeon','C','Gibeon','El-Jib, West Bank',31.85,35.18,'S',["Joshua 10:1–2"],
 "When Adonizedec king of Jerusalem hears that Gibeon has made peace with Israel, “they feared greatly, because Gibeon was a great city, as one of the royal cities,” and all the men of it were mighty.",
 ["The verse gives the city’s standing and says nothing about its size in numbers."])
s('is-jerusalem','C','Jerusalem','Jerusalem',31.78,35.235,'S',["2 Samuel 5:6–7"],
 "David takes “the strong hold of Zion: the same is the city of David.”",
 ["The passage gives no date and does not describe the walls or the layout of the city."])
s('is-bethlehem','C','Bethlehem','Bethlehem, West Bank',31.704,35.2,'S',["Micah 5:2"],
 "Micah says that Bethlehem Ephratah, “though thou be little among the thousands of Judah,” is the place from which the ruler in Israel will come.",
 ["The verse names the town and does not give its size in numbers."])
s('is-jericho','C','Jericho','Tell es-Sultan, near Jericho, West Bank',31.87,35.444,'S',["Joshua 6:20"],
 "At the shout of the people “the wall fell down flat,” and the people go up into the city.",
 ["The verse does not describe the wall and does not give a date."])
s('is-hebron','C','Hebron','Hebron, West Bank',31.53,35.095,'S',["Genesis 23:19"],
 "Abraham buries Sarah in the cave of the field of Machpelah before Mamre: “the same is Hebron in the land of Canaan.”",
 ["The verse names the place and does not describe the cave."])
s('is-lachish','C','Lachish','Tel Lachish',31.565,34.848,'S',["2 Kings 18:14"],
 "Hezekiah “sent to the king of Assyria to Lachish” and says, “I have offended.”",
 ["The verse does not describe the siege of Lachish itself."])
s('is-gath','C','Gath','Tell es-Safi (proposed)',31.70,34.84,'I',["1 Samuel 17:4"],
 "The Philistine champion Goliath comes out of the camp, “named Goliath, of Gath.”",
 ["The site of Gath is proposed and not settled, so the marker is a placement."])
s('is-gaza','C','Gaza','Gaza City',31.50,34.466,'S',["Judges 16:20–21"],
 "The Philistines take Samson, put out his eyes, and “brought him down to Gaza.”",
 ["The verse does not say how far the road from the hill country to Gaza ran."])
s('is-engedi','C','En-gedi','Ein Gedi, by the Dead Sea',31.46,35.39,'S',["1 Samuel 24:1"],
 "Saul is told, “Behold, David is in the wilderness of Engedi.”",
 ["The verse names the wilderness and does not name the cave."])
s('is-gerar','D','Gerar','Tel Haror (proposed)',31.39,34.60,'I',["Genesis 26:1"],
 "In a famine Isaac goes “unto Abimelech king of the Philistines unto Gerar.”",
 ["The site of Gerar is proposed and not settled, so the marker is a placement."])
s('is-beersheba','D','Beersheba','Beersheba',31.25,34.79,'S',["Genesis 21:27–31"],
 "Abraham and Abimelech swear an oath, and Abraham “called that place Beersheba.”",
 ["The verse gives the reason for the name and does not describe the well."])
s('is-kadesh','D','Kadesh-barnea','Ain Qudeirat (proposed)',30.67,34.42,'I',["Joshua 10:41","Numbers 13:26"],
 "Joshua smites the land “from Kadeshbarnea even unto Gaza,” and the wilderness of Paran at Kadesh is where the spies had returned to Moses and Aaron (Numbers 13:26).",
 ["The site of Kadesh-barnea is proposed and not settled, so the marker is a placement."])
s('is-egypt','D','The river of Egypt','Wadi el-Arish, Egypt (proposed)',31.08,33.83,'I',["Numbers 34:5"],
 "The southern border of the land runs from Azmon “unto the river of Egypt,” and ends at the sea.",
 ["Interpreters differ on which watercourse the text means; the map marks the usual proposal and takes no side."])
s('is-ramoth','E','Ramoth-gilead','Tell Ramith, Jordan (proposed)',32.55,36.0,'I',["1 Kings 22:3"],
 "Ahab asks his servants, “Know ye that Ramoth in Gilead is ours?” and Syria still holds it.",
 ["The site is proposed and not settled, so the marker is a placement."])
s('is-jabesh','E','Jabesh-gilead','Tell Maqlub, Jordan (proposed)',32.40,35.65,'I',["1 Samuel 31:11–13"],
 "When the men of Jabesh-gilead hear what the Philistines did to Saul, the valiant men go “all night, and took the body of Saul.”",
 ["The site is proposed and not settled, so the marker is a placement."])
s('is-succoth','E','Succoth','Tell Deir Alla, Jordan (proposed)',32.22,35.55,'I',["Genesis 33:16–17"],
 "After meeting Esau, Jacob journeys to Succoth and “built him an house” and makes booths for his cattle.",
 ["The site is proposed and not settled, so the marker is a placement."])
s('is-jabbok','F','The river Jabbok','Zarqa River, Jordan',32.17,35.72,'C',["Genesis 32:22","Deuteronomy 3:16"],
 "Jacob rises in the night and “passed over the ford Jabbok” with his wives and his children. Moses names the river Jabbok as “the border of the children of Ammon.”",
 ["The verses name the ford and the river and not the point where Jacob crossed."])
s('is-heshbon','E','Heshbon','Tall Hisban, Jordan',31.80,35.80,'S',["Numbers 21:25–26"],
 "Israel dwells in the cities of the Amorites, and “Heshbon was the city of Sihon the king of the Amorites.”",
 ["The identification with the modern site is common and not certain."])
s('is-dibon','E','Dibon','Dhiban, Jordan',31.50,35.78,'S',["Numbers 32:34"],
 "The tribe of Gad takes the land east of the Jordan, and “the children of Gad built Dibon,” with Ataroth and Aroer.",
 ["The verse names the towns and does not give the dates of the building."])

# ---- MOUNTAINS AND RIVERS ----
s('is-kishon','F','The river Kishon','Kishon River (Nahal Qishon)',32.72,35.08,'C',["Judges 5:21"],
 "In Deborah’s song “The river of Kishon swept them away, that ancient river, the river Kishon.”",
 ["The verse does not say where on the river the army was swept away."])
s('is-kanah','F','The river Kanah','Nahal Kanah, West Bank',32.12,34.92,'C',["Joshua 16:8"],
 "The border of Ephraim goes out from Tappuah westward “unto the river Kanah.”",
 ["The identification with the modern stream is proposed and the course is approximate."])
s('is-olivet','F','Mount Olivet','Mount of Olives, Jerusalem',31.778,35.245,'S',["2 Samuel 15:30"],
 "David flees Jerusalem and goes up “the ascent of mount Olivet,” weeping, with his head covered and his feet bare.",
 ["The verse names the ascent and does not describe the road."])
s('is-moriah','F','Mount Moriah','Temple Mount, Jerusalem',31.778,35.235,'C',["2 Chronicles 3:1","Genesis 22:2"],
 "Solomon begins to build the house of the LORD at Jerusalem “in mount Moriah.” Genesis names “the land of Moriah” as the place of Abraham’s offering and does not name a mountain.",
 ["The two passages are not joined in the text; the map marks only the mountain 2 Chronicles names."])
s('is-zion','F','Mount Zion','City of David, Jerusalem',31.772,35.228,'C',["Psalm 48:2"],
 "The psalm sings that “the joy of the whole earth, is mount Zion,” on the sides of the north, the city of the great King.",
 ["The name Zion is used in the text for more than one part of Jerusalem, so the marker is a placement."])
s('is-jordan','F','The Jordan','Jordan River, near Jericho',31.80,35.535,'S',["Joshua 3:15–17"],
 "When the priests who bear the ark come to the Jordan, the waters from above stand and rise up “upon an heap,” and all Israel passes over on dry ground.",
 ["The passage names the place of the crossing only as “right against Jericho.”"])
s('is-nebo','F','Mount Nebo','Mount Nebo, Jordan',31.767,35.725,'C',["Deuteronomy 34:1"],
 "Moses goes up from the plains of Moab “unto the mountain of Nebo, to the top of Pisgah, that is over against Jericho.”",
 ["The text names Nebo and Pisgah together and does not fix the exact summit."])
s('is-arnon','F','The river Arnon','Wadi Mujib, Jordan',31.47,35.72,'C',["Numbers 21:13"],
 "The text records that “Arnon is the border of Moab, between Moab and the Amorites.”",
 ["The verse names the river as a border and does not trace its course."])
s('is-zered','F','The brook Zered','Wadi Hasa, Jordan (proposed)',31.07,35.58,'I',["Deuteronomy 2:13"],
 "Moses tells Israel, “get you over the brook Zered,” and they go over it.",
 ["The identification with the modern wadi is proposed, so the marker is a placement."])
s('is-besor','F','The brook Besor','Wadi Gaza (proposed)',31.35,34.55,'I',["1 Samuel 30:9–10"],
 "David and his six hundred men “came to the brook Besor,” where those who were too faint stay behind.",
 ["The identification with the modern wadi is proposed, so the marker is a placement."])


# ---- ACTS 11 ----
s('a11-jerusalem','J','Jerusalem','Jerusalem',31.78,35.22,'S',["Acts 11:22"],
 "Jerusalem is named once, in verse 22. “The church which was in Jerusalem” hears “tidings of these things,” and they “sent forth Barnabas, that he should go as far as Antioch.”",
 ["Verse 19 gives the cause of the scattering as the persecution about Stephen and names no place for it, so the map does not make Jerusalem the starting point of the scattering.","The passage does not say how Barnabas travelled from Jerusalem to Antioch, or how long it took."])
s('a11-phenice','R','Phenice','Coast of Lebanon, near Tyre and Sidon',33.45,35.40,'C',["Acts 11:19"],
 "Phenice is one of the three places the scattered believers “travelled as far as,” preaching the word “to none but unto the Jews only.”",
 ["The text names the region Phenice and no city in it, so the marker is a placement on the coast.","“As far as” gives the limit of the travel. The verse does not say the believers went to the three places in that order or by what road, and it describes no event in Phenice."])
s('a11-cyprus','R','Cyprus','Cyprus',35.05,33.20,'C',["Acts 11:19","Acts 11:20"],
 "Cyprus is named twice. It is one of the places the scattered believers “travelled as far as,” and it is named as where some of the men were from: “some of them were men of Cyprus and Cyrene.”",
 ["Acts 11 names the island and no city, so the marker is placed at the centre of the island and the passage does not identify the point plotted.","The passage does not say what the believers did on the island, or that the men of Cyprus came to Antioch directly from it."])
s('a11-cyrene','O','Cyrene','Shahhat, Libya',32.82,21.86,'S',["Acts 11:20"],
 "Cyrene is named once, in verse 20, as where some of the men were from: “some of them were men of Cyprus and Cyrene.” These men, “when they were come to Antioch,” spoke “unto the Grecians, preaching the Lord Jesus.”",
 ["The phrase “men of Cyprus and Cyrene” names where these men were from. It does not say when they left, or whether they were born there or lived there.","The passage gives no route between Cyrene and Antioch, and the map draws none. Cyrene lies far west of the other places, so the With Cyrene Map View is needed to see it; that distance is map orientation and not a travel claim."])
s('a11-antioch','A','Antioch','Antakya, Turkey',36.20,36.16,'S',["Acts 11:19","Acts 11:20–24","Acts 11:25–26"],
 "Antioch appears in every part of the passage: the scattered believers travel as far as it, men of Cyprus and Cyrene speak there, a great number believe, Barnabas is sent there, and Barnabas brings Saul there for a whole year.",
 ["Acts 11 says only “Antioch.” The city on the Orontes in Syria is the one commonly identified with it, and the map follows that identification; another city of the same name is known.","The text calls the hearers “the Grecians” and does not say more about who they were; this map does not decide that question.","The passage gives no route to Antioch from any of the other places, and no calendar date for the year."])
s('a11-tarsus','T','Tarsus','Tarsus, Turkey',36.92,34.89,'S',["Acts 11:25–26"],
 "Barnabas goes “to Tarsus, for to seek Saul.” Verse 26 says that when he “had found him, he brought him unto Antioch.”",
 ["The passage does not say where Barnabas found Saul, only that he went to Tarsus to seek him.","Verse 25 gives no route between Antioch and Tarsus, and the map draws none. The passage ends at Antioch, not at Tarsus."])

GLOBAL_SILENT=["Placements are the map’s, not the text’s, wherever a stop is tagged Shown by the context or Inferred.","The “Then and Now” names are modern places near the ancient sites; they are an aid to finding the place, not a claim about the exact site.","The map shows no modern borders, and it does not label the land of Israel and the West Bank by country."]

LABELS={
 'lands':[('Mediterranean Sea',19.5,34.6,16),('Black Sea',34.0,43.2,14),('Persian Gulf',49.9,27.9,12),('Red Sea',35.5,26.2,12)],
 'israel':[('Mediterranean Sea',34.05,32.3,13),('Sea of Galilee',35.62,32.93,8),('Dead Sea',35.52,31.3,10),('GALILEE',35.15,32.92,11),('SAMARIA',35.05,32.38,11),('JUDAH',35.0,31.6,11),('NEGEV',34.9,30.95,11),('GILEAD',35.95,32.2,11),('MOAB',35.9,31.35,11),('EDOM',35.45,30.55,11)],
 'routes':[('Mediterranean Sea',31.9,33.15,13),('Gulf of Suez',32.55,28.55,10),('Gulf of Aqaba',34.95,28.6,10),('EGYPT',31.75,29.55,13),('SINAI',33.6,29.5,13),('NEGEV',34.7,30.9,12),('EDOM',35.35,30.1,12),('MOAB',35.8,31.35,12),('CANAAN',35.0,32.55,12)],
 'david':[('PHILISTIA',34.72,31.46,12),('JUDAH',35.08,31.40,12),('Dead Sea',35.45,31.62,10)],
 'samson':[('Mediterranean Sea',34.37,31.75,11),('PHILISTIA',34.7,31.45,12),('JUDAH',35.12,31.55,12)],
 'ruth':[('Dead Sea',35.47,31.62,11),('MOAB',35.85,31.32,13),('JUDAH',35.2,31.88,12)],
 'elijah':[('Mediterranean Sea',34.1,32.7,11),('Sea of Galilee',35.62,32.82,8),('Dead Sea',35.47,31.45,9),('SAMARIA',35.0,32.20,10),('GILEAD',35.95,32.25,10),('SYRIA',36.15,33.35,11),('SINAI',33.9,28.95,11),('NEGEV',34.7,30.6,11)],
 'acts11':[('Mediterranean Sea',32.0,32.7,12),('SYRIA',36.55,35.0,11),('CILICIA',35.6,37.2,10),('LIBYA',22.4,31.7,11)],
 'churches':[('Aegean Sea',26.45,38.2,13),('ASIA',28.95,38.95,13)],
}

# David story cards (Bible Story Map). where = the map's orientation; persons are checked against the stop's own passages by chk.py;
# david = "In David’s Story", written only where it adds text-grounded narrative orientation beyond What Happens Here (omitted otherwise).
CARDS.update({
'd-bethlehem':dict(where="In the hill country of Judah, a little south of Jerusalem.",persons=['Samuel','Jesse','David'],
 david="The choice comes before any deed of David’s: the LORD tells Samuel, “I have provided me a king among his sons,” and David is anointed before the contest, the pursuit and the kingship that follow on this map."),
'd-elah':dict(where="In the Shephelah, the low hills between the hill country of Judah and the coastal plain, west of Bethlehem.",persons=['Saul','David','Goliath'],
 david="David states the ground of the contest himself: he comes “in the name of the LORD of hosts,” and “the battle is the LORD’s.”"),
'd-gibeah':dict(where="In the hill country just north of Jerusalem.",persons=['Saul','David']),
'd-nob':dict(where="On this map, the marker is on the ridge north-east of Jerusalem. The site is proposed, not fixed.",persons=['David','Ahimelech','Doeg','Saul']),
'd-gath':dict(where="On the western edge of the Shephelah, toward the Philistine coastal plain.",persons=['David','Achish'],
 david="The servants of Achish repeat the song of the women (compare 1 Samuel 18:7), so what began at Gibeah is known in Gath."),
'd-adullam':dict(where="On this map, the marker is in the Shephelah, a little south of the Valley of Elah. The cave’s site is not fixed.",persons=['David'],
 david="At Nob Ahimelech asks why David is alone (1 Samuel 21:1). Here his brethren and all his father’s house go down to him, and a company gathers under him."),
'd-engedi':dict(where="On the western shore of the Dead Sea, east of the hill country of Judah.",persons=['Saul','David'],
 david="David holds back from a man he calls “the anointed of the LORD,” though he had himself been anointed at Bethlehem (1 Samuel 16:13). This place sets the two anointings side by side."),
'd-ziklag':dict(where="On this map, the marker is in the south-west, where the hill country gives way to the Negev. The site is proposed, not fixed.",persons=['David','Achish'],
 david="Ziklag is where David is when the news of Saul’s death reaches him (2 Samuel 1:1–4). Hebron, the next place on this map, is where the LORD tells him to go up (2 Samuel 2:1)."),
'd-hebron':dict(where="In the hill country of Judah, south of Bethlehem.",persons=['David']),
'd-jerusalem':dict(where="In the hill country of Judah, north of Bethlehem and Hebron.",persons=['David'],
 david="The text sets the two reigns side by side: in Hebron David reigned over Judah seven years and six months, and in Jerusalem “thirty and three years over all Israel and Judah.”"),
})


# Samson story cards (Bible Story Map). where = the map's orientation; persons are checked against the stop's own passages by chk.py;
# narr = "In Samson’s Story", written only where it adds text-grounded narrative orientation beyond What Happens Here (omitted otherwise).
CARDS.update({
'sm-zorah':dict(where="In the foothills on the western edge of the hill country, west of Jerusalem.",persons=['Samson','Manoah','the angel of the LORD'],
 narr="Before Samson is born the angel says what the child will do: he “shall begin to deliver Israel out of the hand of the Philistines” (Judges 13:5)."),
'sm-timnath':dict(where="In the foothills a little west of Zorah, where the hill country gives way to the plain.",persons=['Samson'],
 narr="The text gives a reason for the match that Samson’s parents did not know: “it was of the LORD, that he sought an occasion against the Philistines: for at that time the Philistines had dominion over Israel” (Judges 14:4)."),
'sm-ashkelon':dict(where="On the Mediterranean coast, north of Gaza.",persons=[],
 narr="The garments taken here are given to “them which expounded the riddle” (Judges 14:19), the riddle Samson put at the feast in Timnath (Judges 14:12–14)."),
'sm-etam':dict(where="On this map, the marker is in the hills of Judah, east of Timnath. The sites of the rock Etam and of Lehi are not fixed.",persons=['Samson','the men of Judah'],
 narr="At Zorah the angel said the child would begin to deliver Israel out of the hand of the Philistines (Judges 13:5). Here men of Judah, saying “the Philistines are rulers over us,” come “to bind thee, that we may deliver thee into the hand of the Philistines” (Judges 15:11–12)."),
'sm-gaza1':dict(where="On the Mediterranean coast, in the south of the Philistine plain.",persons=['Samson','the Gazites'],
 narr="Samson’s first scene at Gaza. In scene 7 the Philistines bring him down to Gaza (Judges 16:21)."),
'sm-sorek':dict(where="On this map, the marker is placed along the valley of Sorek, west of Jerusalem and close to Zorah. The text names the valley, not a town in it.",persons=['Samson','Delilah','the lords of the Philistines'],
 narr="Samson’s answer ties this scene to the first: “I have been a Nazarite unto God from my mother’s womb” (Judges 16:17), the word the angel used at Zorah (Judges 13:5)."),
'sm-gaza2':dict(where="On the Mediterranean coast, at the same marker as scene 5.",persons=['Samson','the lords of the Philistines'],
 narr="The account ends where it began. Samson is buried “between Zorah and Eshtaol in the buryingplace of Manoah his father” (Judges 16:31), the same ground where the Spirit first began to move him (Judges 13:25)."),
})

# The Land of Israel place cards (regional map). Fields: where (map orientation), events, persons, why.
# Region is the stop's phase; Nearby is computed in the page from the marker positions; In Scripture is the stop's text above.
# Every person is checked against the stop's own passages by chk.py.
CARDS.update({
'is-dan':dict(where="In the far north of the Land, a little south-west of Mount Hermon.",
 events=["The tribe of Dan takes Laish and names it Dan","The tribes gather “from Dan even to Beersheba”"],persons=['Dan'],
 why="Dan is the north end of the line that names the whole Land, so knowing where it lies gives the reader the north end of that line."),
'is-hazor':dict(where="In the north of the Land, north of the sea of Chinnereth and south of Dan.",
 events=["Joshua takes Hazor and burns it with fire"],persons=['Joshua'],
 why="Hazor is named as the head of the kingdoms around it, and it lies north of the sea of Chinnereth, so the reader can see how far north Joshua’s account reaches."),
'is-chinnereth':dict(where="In the north-east of the Land, a lake on the eastern side of Galilee, south of Hazor.",
 events=["The eastern border of the Land is drawn along the sea of Chinnereth"],persons=[],
 why="The Gospels call the same water the sea of Galilee, so knowing the Old Testament name links the border of Numbers 34 to the setting of many Gospel scenes."),
'is-hermon':dict(where="At the far north-east of the Land, north-east of Dan.",
 events=["The land taken east of the Jordan is named “from the river of Arnon unto mount Hermon”"],persons=[],
 why="Hermon is a mountain the text uses as a boundary marker, and it stands near Dan at the north end of the Land."),
'is-tabor':dict(where="In the north of the Land, on the north-east side of the Jezreel plain, south-west of the sea of Chinnereth.",
 events=["Deborah tells Barak to draw toward Tabor with ten thousand men","Sisera is told that Barak has gone up to Tabor","Barak goes down from the mountain with ten thousand men after him"],persons=['Deborah','Barak','Sisera'],
 why="Tabor is the mountain where Barak’s army gathers before the battle. Seeing it at the edge of the Jezreel plain helps the reader see the ground the account moves across."),
'is-carmel':dict(where="In the north-west of the Land, a mountain by the Mediterranean coast.",
 events=["Elijah tells Ahab to gather all Israel and the prophets to Mount Carmel"],persons=['Elijah','Ahab'],
 why="Carmel is the mountain Elijah names for the gathering, and on this map it stands on the coast, west of the plain of Jezreel."),
'is-megiddo':dict(where="In the north of the Land, on the western side of the Jezreel plain.",
 events=["Deborah’s song names “the waters of Megiddo”","Josiah goes out against Pharaoh Necho and is slain at Megiddo"],persons=['Josiah'],
 why="Megiddo is named in two accounts centuries apart, and seeing it on the Jezreel plain shows that both are set in the same part of the Land."),
'is-jezreel':dict(where="In the north of the Land, on the eastern side of the Jezreel plain, north-west of Mount Gilboa.",
 events=["Naboth the Jezreelite has a vineyard in Jezreel, near Ahab’s palace"],persons=['Naboth','Ahab'],
 why="Jezreel is where the account of Naboth’s vineyard is set, and it lies near Mount Gilboa and Megiddo on the same plain."),
'is-gilboa':dict(where="In the north of the Land, a mountain on the southern side of the Jezreel plain, south-east of Jezreel.",
 events=["The men of Israel flee before the Philistines and fall slain in mount Gilboa"],persons=[],
 why="Gilboa is the mountain named as the place Israel fell before the Philistines, at the edge of the Jezreel plain."),
'is-dothan':dict(where="In the hill country in the north of the Land, south of the Jezreel plain and north of Samaria.",
 events=["Joseph finds his brothers in Dothan","The brothers sell Joseph to the Ishmeelites"],persons=['Joseph','Reuben','Judah'],
 why="Dothan is where Joseph finds his brothers, and it lies in the hill country between the Jezreel plain and Samaria."),
'is-samaria':dict(where="In the hill country of the middle of the Land, north-west of Shechem.",
 events=["Omri buys the hill Samaria and builds on it"],persons=['Omri','Shemer'],
 why="Samaria is a hill bought and built on, so locating it north-west of Shechem shows where Omri’s city stood among the other places on this map."),
'is-shechem':dict(where="In the hill country of the middle of the Land, in the pass between Mount Ebal and Mount Gerizim.",
 events=["The blessing is to be put upon Gerizim and the curse upon Ebal","Joshua gathers all the tribes of Israel to Shechem"],persons=['Joshua'],
 why="Shechem and its two mountains are named at the entrance to the Land and again when Joshua gathers the tribes, so the reader sees one place doing two jobs in the record."),
'is-shiloh':dict(where="In the hill country of the middle of the Land, south of Shechem and north of Bethel.",
 events=["The congregation of Israel assembles at Shiloh and sets up the tabernacle"],persons=[],
 why="Shiloh is where the tabernacle is set up, in the hill country between Shechem and Bethel."),
'is-bethel':dict(where="In the hill country of the middle of the Land, north of Jerusalem and south of Shiloh.",
 events=["Jacob wakes from his dream","Jacob names the place Bethel, which had been called Luz"],persons=['Jacob'],
 why="Bethel is named for what Jacob says at the place, and it lies on the hill country north of Jerusalem."),
'is-joppa':dict(where="On the Mediterranean coast in the west of the Land, west of Jerusalem.",
 events=["Jonah goes down to Joppa and finds a ship going to Tarshish"],persons=['Jonah'],
 why="Joppa is the port from which Jonah takes ship, and it lies on the coast west of Jerusalem."),
'is-gibeon':dict(where="In the hill country, a short way north-west of Jerusalem.",
 events=["Adonizedec king of Jerusalem hears that Gibeon has made peace with Israel and fears greatly"],persons=['Adonizedec','Joshua'],
 why="Gibeon is named as a city great enough to alarm the king of Jerusalem, and it lies a short way north-west of Jerusalem."),
'is-jerusalem':dict(where="In the hill country, between the Mediterranean coast and the Dead Sea.",
 events=["David takes the strong hold of Zion, the city of David"],persons=['David'],
 why="Jerusalem is the city David takes, and the hills around it, Olivet, Moriah and Zion, are marked separately on this map."),
'is-bethlehem':dict(where="In the hill country of Judah, a short way south of Jerusalem.",
 events=["Micah names Bethlehem Ephratah as the place from which the ruler in Israel will come"],persons=[],
 why="Bethlehem lies a short way south of Jerusalem, so the reader can see how near the town named in Micah 5:2 is to the city."),
'is-jericho':dict(where="In the Jordan valley, on the west side of the river and north of the Dead Sea.",
 events=["The wall falls at the shout of the people","The people go up into the city"],persons=[],
 why="Jericho stands near the Jordan crossing on this map, so the reader can see the first city after the crossing in relation to the river."),
'is-hebron':dict(where="In the hill country of Judah, south of Bethlehem and Jerusalem.",
 events=["Abraham buries Sarah in the cave of the field of Machpelah"],persons=['Abraham','Sarah'],
 why="Hebron is the town the text names as the place of Sarah’s burial, in the hill country south of Bethlehem."),
'is-lachish':dict(where="Between the hill country of Judah and the coastal plain, south-west of Jerusalem.",
 events=["Hezekiah sends to the king of Assyria at Lachish and says he has offended"],persons=['Hezekiah'],
 why="Lachish is where the king of Assyria is when Hezekiah sends to him, and it lies south-west of Jerusalem, toward the coast."),
'is-gath':dict(where="On the edge of the coastal plain, west of Bethlehem and north of Lachish. The marker is a proposed placement.",
 events=["Goliath of Gath comes out of the Philistine camp"],persons=['Goliath'],
 why="Gath is named as the home of Goliath. This map places it in the Philistine country west of the hill country."),
'is-gaza':dict(where="On the southern coastal plain, in the south-west of the Land, near the Mediterranean.",
 events=["The Philistines put out Samson’s eyes and bring him down to Gaza"],persons=['Samson'],
 why="Gaza is the city the Philistines bring Samson down to, in the far south-west of the Land."),
'is-engedi':dict(where="On the western shore of the Dead Sea, east of Hebron.",
 events=["Saul is told that David is in the wilderness of Engedi"],persons=['Saul','David'],
 why="En-gedi is named as a wilderness where David is, on the western shore of the Dead Sea."),
'is-gerar':dict(where="In the south-west of the Land, north-west of Beersheba. The marker is a proposed placement.",
 events=["In a famine Isaac goes to Abimelech king of the Philistines at Gerar"],persons=['Isaac','Abimelech'],
 why="Gerar is where Isaac meets Abimelech, in Philistine country near the south-west of the Land."),
'is-beersheba':dict(where="In the south of the Land, at the south end of the settled country.",
 events=["Abraham and Abimelech swear an oath","Abraham names the place Beersheba"],persons=['Abraham','Abimelech'],
 why="Beersheba is the south end of the line that names the whole Land, so knowing where it lies fixes the south end of the line whose north end is Dan."),
'is-kadesh':dict(where="In the far south of the Land, in the wilderness south of Beersheba. The marker is a proposed placement.",
 events=["The spies return to Moses and Aaron at Kadesh","Joshua smites the land from Kadesh-barnea to Gaza"],persons=['Moses','Aaron','Joshua'],
 why="Kadesh-barnea is named as a southern limit of Joshua’s conquest and as the place the spies return to, in the wilderness south of the Land."),
'is-egypt':dict(where="On the south-west edge of the Land, south-west of Gerar and Beersheba. The marker is a proposed placement.",
 events=["The southern border of the Land runs to the river of Egypt"],persons=[],
 why="The river of Egypt is named as the south-western end of the border, and this map marks the usual proposal."),
'is-ramoth':dict(where="East of the Jordan, in the north of Gilead, east of Mount Gilboa. The marker is a proposed placement.",
 events=["Ahab asks his servants whether Ramoth in Gilead is ours"],persons=[],
 why="Ramoth-gilead is a city east of the Jordan that Syria still holds in this account."),
'is-jabesh':dict(where="East of the Jordan, in Gilead, north of the Jabbok. The marker is a proposed placement.",
 events=["The valiant men of Jabesh-gilead go all night and take the body of Saul"],persons=['Saul'],
 why="Jabesh-gilead lies across the Jordan from Mount Gilboa, and both stops come from the same chapter of 1 Samuel."),
'is-succoth':dict(where="East of the Jordan, near the Jabbok. The marker is a proposed placement.",
 events=["Jacob journeys to Succoth","Jacob builds a house and makes booths for his cattle"],persons=['Jacob','Esau'],
 why="Succoth is where Jacob stops after meeting Esau, in the country east of the Jordan near the Jabbok."),
'is-heshbon':dict(where="East of the Jordan, between the Jabbok and the Arnon.",
 events=["Israel dwells in the cities of the Amorites","Heshbon is the city of Sihon"],persons=['Sihon'],
 why="Heshbon is the city of Sihon king of the Amorites, in the country east of the Jordan between the Jabbok and the Arnon."),
'is-dibon':dict(where="East of the Dead Sea, just north of the Arnon.",
 events=["The children of Gad build Dibon, with Ataroth and Aroer"],persons=[],
 why="Dibon is one of the towns the tribe of Gad builds east of the Jordan, just north of the Arnon."),
'is-jabbok':dict(where="East of the Jordan, a river that runs west to the Jordan. The marker is a point on its course.",
 events=["Jacob passes over the ford Jabbok with his wives and children","The Jabbok is named as the border of the children of Ammon"],persons=[],
 why="The Jabbok is both a place Jacob crosses and a border Moses names, and it divides the country east of the Jordan."),
'is-kishon':dict(where="In the north of the Land, a river that runs from the Jezreel plain to the Mediterranean, near Mount Carmel.",
 events=["The river Kishon sweeps the enemy away"],persons=[],
 why="The Kishon is the river of Deborah’s song, and it runs past the plain where the account of Deborah and Barak is set."),
'is-kanah':dict(where="In the west of the Land, a stream north-east of Joppa that runs toward the Mediterranean.",
 events=["The border of Ephraim goes out from Tappuah westward to the river Kanah"],persons=[],
 why="The Kanah is named as part of the border of Ephraim, on the west side of the Land."),
'is-olivet':dict(where="Just east of Jerusalem.",
 events=["David goes up the ascent of mount Olivet, weeping"],persons=['David'],
 why="Olivet stands just east of Jerusalem, so David’s flight from the city can be followed outward on the map."),
'is-moriah':dict(where="In Jerusalem, a little north of Mount Zion on this map.",
 events=["Solomon begins to build the house of the LORD in mount Moriah","Genesis names the land of Moriah as the place of the offering of Isaac"],persons=['Solomon','David','Isaac'],
 why="Moriah is named for Solomon’s building of the house of the LORD, in Jerusalem."),
'is-zion':dict(where="In Jerusalem, a little south-west of Mount Moriah on this map.",
 events=["The psalm sings of mount Zion, the city of the great King"],persons=[],
 why="Zion is a name the text uses for Jerusalem, so the map shows one placement and says so."),
'is-jordan':dict(where="In the Jordan valley, south-east of Jericho and north of the Dead Sea.",
 events=["The waters stand upon an heap","All Israel passes over on dry ground"],persons=[],
 why="The Jordan is the river Israel crosses into the Land, near Jericho."),
'is-nebo':dict(where="East of the Jordan, east of the north end of the Dead Sea and across from Jericho.",
 events=["Moses goes up from the plains of Moab to the top of Pisgah"],persons=['Moses'],
 why="Nebo is the mountain from which Moses is shown the land, across the river from Jericho."),
'is-arnon':dict(where="East of the Dead Sea, a river that runs west to the Dead Sea. The marker is a point on its course.",
 events=["The Arnon is named as the border of Moab"],persons=[],
 why="The Arnon is named as the border of Moab, and it marks the south side of the country east of the Jordan on this map."),
'is-zered':dict(where="South-east of the Dead Sea, south of the Arnon. The marker is a proposed placement.",
 events=["Israel goes over the brook Zered"],persons=[],
 why="The Zered is a brook Israel crosses in the wilderness, south of the Arnon."),
'is-besor':dict(where="In the south-west of the Land, south-east of Gaza. The marker is a proposed placement.",
 events=["David and six hundred men come to the brook Besor","Those too faint stay behind at the brook"],persons=['David'],
 why="The Besor is a brook where part of David’s company stays behind, in the south-west of the Land."),
})


# From Egypt to the Land (journey map) cards. Fields: where (map orientation, qualified), persons (checked against the stop's passages by chk.py), why.
# What Happens Here, In the Biblical Record and Key Passages come from the stop's own text and passages; the record is derived from the references in page.js.
CARDS.update({
'r-rameses':dict(persons=[],places=[],
 where="In Egypt, at the eastern edge of the Nile delta, where the map places it. The site of Rameses is disputed and the marker is a proposal.",
 why="The journey in the atlas begins here: the text says the children of Israel journeyed from Rameses to Succoth."),
'r-succoth':dict(persons=['Moses','Pharaoh'],places=[],
 where="East of Rameses, at the edge of the wilderness, where the map places it. The text names Succoth and Etham and does not give their sites.",
 why="The text gives the reason for the way the people go: God does not lead them by the way of the Philistines, and the pillar of cloud and of fire leads them."),
'r-redsea':dict(persons=['Moses','Pharaoh'],places=[],
 where="Near the Suez isthmus, where the map places it. The text does not locate the crossing, and the marker is one proposal.",
 why="The text brings Israel out of the sea into the wilderness of Shur (Exodus 15:22, the next stop’s passage), so this is the last stop before the wilderness stage begins."),
'r-marah':dict(persons=['Moses'],places=[],
 where="South-east of the crossing, in the wilderness of Shur, where the map places it. The site of Marah is not fixed.",),
'r-elim':dict(persons=[],places=[],
 where="South of Marah, where the map places it. Elim is named once, and the marker is a proposed site.",),
'r-rephidim':dict(persons=['Moses','Aaron','Hur','Joshua','Amalek'],places=[],
 where="West of Mount Sinai, where the map places it. The site of Rephidim is not fixed.",
 why="Exodus 19:2 says Israel departed from Rephidim and came to the wilderness of Sinai, so Rephidim is the stop immediately before Mount Sinai in the text as well as in the atlas."),
'r-sinai':dict(persons=['Moses'],places=[],
 where="In the south of the Sinai peninsula, on the traditional site. The text does not fix the mountain’s site, and traditions differ.",
 why="Exodus 19:1 dates the arrival to the third month after Israel went forth out of Egypt, the first stop in this atlas whose passage gives a time since the departure."),
'r-kadesh':dict(persons=['Moses','Aaron','Caleb','Miriam'],places=[],
 where="Where the wilderness meets the south of Canaan, as the map places it. Kadesh is named repeatedly, and the site is proposed.",
 why="Numbers 13, 14 and 20 all name Kadesh, so one marker stands for events the text records across the forty years of Numbers 14:33–34; Numbers 20:22 then has Israel journey from Kadesh to Mount Hor."),
'r-hor':dict(persons=['Moses','Aaron','Eleazar'],places=[],
 where="East of Kadesh, at the border of Edom, on the traditional site. The text names Mount Hor and the map’s site is the traditional one.",
 why="Mount Hor is the last stop of the wilderness stage in the atlas; Numbers 20:21–22 has Israel turning away from Edom and journeying from Kadesh to the mount."),
'r-heshbon':dict(persons=['Sihon'],places=[],
 where="East of the Jordan, north-east of the Dead Sea. The text names Heshbon as the city of Sihon, and the modern site is the usual identification.",
 why="Heshbon begins the stage east of the Jordan, and here the text speaks of Israel dwelling in cities, not only passing through."),
'r-nebo':dict(persons=['Moses'],places=[],
 where="East of the Jordan, over against Jericho according to Deuteronomy 34:1. The modern identification is traditional.",
 why="Deuteronomy 34:1 sets Nebo over against Jericho, and the next stop, Gilgal, lies in the east border of Jericho (Joshua 4:19), so the route turns from the east side of the Jordan toward the crossing."),
'r-gilgal':dict(persons=['Joshua'],places=[],
 where="In the Jordan valley, in the east border of Jericho according to Joshua 4:19. The exact site is not fixed.",
 why="Gilgal is the first stop west of the Jordan, so here the route passes from the east side of the river into the Land; Joshua 4:19 dates the arrival."),
'r-jericho':dict(persons=['Joshua','Rahab'],places=[],
 where="In the Jordan valley, west of the river. The text names Jericho and the site is well known.",
 why="The map follows the order of the book of Joshua, in which Jericho is taken before Ai."),
'r-ai':dict(persons=['Joshua','Achan'],places=[],
 where="In the hill country near Bethel. The site of Ai is debated, and the marker is one proposal.",
 why="Ai follows Jericho in the order of the book of Joshua, and the text places it beside Bethaven, east of Bethel, so the route moves up from the Jordan valley toward Bethel."),
'r-gibeon':dict(persons=['Joshua','Adonizedec'],places=[],
 where="In the hill country north-west of Jerusalem. The text names Gibeon and its modern site is well attested.",
 why="Joshua 10:7 and 10:9 have Joshua going up from Gilgal to Gibeon, which ties this stop back to the camp at Gilgal."),
'r-hazor':dict(persons=['Joshua','Jabin'],places=[],
 where="In the far north of the Land, above the sea of Chinnereth. The text names Hazor.",
 why="Hazor is the northernmost stop in the atlas; Joshua 11:1–3 speaks of kings in the north who gather against Joshua, so the route moves from Gibeon to the far north."),
'r-shechem':dict(persons=['Joshua'],places=[],
 where="In the hill country in the middle of the Land, between Mount Ebal and Mount Gerizim (Joshua 8:30–35). The text names Shechem.",
 why="Shechem is the last stop in the atlas’s sequence and lies in the middle of the Land, after the stops at Gibeon in the south and Hazor in the north."),
})

# Final pre-publication pass (Land of Israel): Key Events removed from every place card because each
# restated the In Scripture text above it; Mount Tabor orientation made less precise.
for _k,_v in CARDS.items():
    if _k.startswith('is-'): _v.pop('events',None)
# Ruth story cards (Bible Story Map). where = the map's orientation; persons are checked against the stop's own passages by chk.py;
# narr = "In Ruth’s Story", written only where it adds text-grounded narrative orientation beyond What Happens Here (omitted otherwise).
CARDS.update({
'ru-moab':dict(where="On this map, the marker is on the plateau east of the Dead Sea. The text names the country of Moab and no town in it.",persons=['Elimelech','Naomi','Mahlon','Chilion','Orpah','Ruth'],
 narr="Ruth is first named here, as one of two women of Moab whom Naomi’s sons marry (Ruth 1:4)."),
'ru-road':dict(where="On this map, the marker stands for the return from Moab to Bethlehem and is placed near the Dead Sea, between the two. The text says they “went on the way” and gives no road and no stops.",persons=['Naomi','Ruth','Orpah'],
 narr="Orpah goes back to her people while Ruth clings to Naomi (Ruth 1:14–15). The two arrive “in the beginning of barley harvest” (Ruth 1:22), the time of the next scene."),
'ru-fields':dict(where="At Bethlehem. The text names the town and does not say where Ruth’s field lay; the map uses the one Bethlehem marker.",persons=['Ruth','Boaz','Naomi'],
 narr="Boaz is introduced here as “of the family of Elimelech” (Ruth 2:1), and Naomi says he is “one of our next kinsmen” (Ruth 2:20)."),
'ru-floor':dict(where="On this map, the marker is the Bethlehem marker. The text puts Boaz at “the threshingfloor” and gives no site, so this is a placement and not a located threshing floor.",persons=['Ruth','Boaz','Naomi'],
 narr="Boaz tells Ruth that “there is a kinsman nearer than I” (Ruth 3:12), the matter he takes up in the next scene."),
'ru-gate':dict(where="At Bethlehem. The text names “the gate” and does not fix its site; the map uses the one Bethlehem marker.",persons=['Boaz','Ruth','Naomi','the elders'])
})

CARDS['is-tabor']['where']='In the north of the Land, between the Jezreel plain and the sea of Chinnereth.'

# Elijah and Elisha cards (Ministry Transition). where = the map's orientation; persons are checked against the stop's own passages by chk.py;
# narr = "In the Ministry", written only where it adds text-grounded context beyond What Happens Here (omitted for Cherith, Zarephath, Beersheba and Samaria).
CARDS.update({
'e-tishbe':dict(where="On this map, the marker is placed in Gilead, east of the Jordan. The text calls Elijah “the Tishbite” and says he was “of the inhabitants of Gilead,” and it fixes no site.",persons=['Ahab','Jezebel'],
 narr="Elijah first appears in the book here (1 Kings 17:1), straight after the account of Ahab’s reign (1 Kings 16:29–33)."),
'e-cherith':dict(where="On this map, the marker is placed east of the Jordan, in Gilead. The text says “turn thee eastward” and that the brook is “before Jordan,” and it fixes no site.",persons=[]),
'e-zarephath':dict(where="On the coast to the north, outside Israel. The text says Zarephath “belongeth to Zidon”; the marker follows the usual identification of the site.",persons=[]),
'e-carmel':dict(where="On the coast, west of the plain of Jezreel. The text names Mount Carmel and does not name the spot of the altar.",persons=['Ahab','the prophets of Baal'],
 narr="Elijah says here, “I, even I only, remain a prophet of the LORD” (1 Kings 18:22), and says something like it at Horeb (1 Kings 19:10, 14)."),
'e-jezreel':dict(where="In the north of Israel, on the eastern side of the plain of Jezreel, north-east of Carmel. The text names Jezreel.",persons=['Ahab']),
'e-jezreel2':dict(where="In the north of Israel, on the eastern side of the plain of Jezreel, north-east of Carmel. The text names Jezreel.",persons=['Ahab','Naboth','Jezebel','Elijah'],
 narr="1 Kings 21 follows the call of Elisha in the text (1 Kings 19:19–21), but the passage names Elijah, Ahab, Jezebel and Naboth, and Elisha does not appear in it."),
'e-beersheba':dict(where="At the southern edge of Judah. The text says Beersheba “belongeth to Judah.”",persons=['Ahab','Jezebel']),
'e-horeb':dict(where="On this map, the marker follows the traditional Sinai site, far to the south-west. The text names Horeb, the mount of God, and does not locate it.",persons=['Hazael','Jehu','Elisha'],
 narr="Elisha is first named here, as the one Elijah is to anoint “to be prophet in thy room” (1 Kings 19:16). Elijah finds him in the next scene."),
'e-abel':dict(where="On this map, the marker is placed in the Jordan valley, in the north of the Land. The text names Abelmeholah as Elisha’s town and does not say where he was plowing.",persons=['Elijah','Elisha','Shaphat'],
 narr="At Horeb Elijah is told to anoint Elisha “to be prophet in thy room” (1 Kings 19:16). Here the passage records the mantle cast upon him and that he “ministered unto him” (1 Kings 19:21)."),
'e-bethel':dict(where="In the hill country north of Jerusalem and north-west of Jericho. The text names Bethel.",persons=['Elijah','Elisha','the sons of the prophets']),
'e-bethel2':dict(where="In the hill country north of Jerusalem and north-west of Jericho. The text names Bethel.",persons=[],
 narr="Elijah has been taken up (2 Kings 2:11), and this passage speaks only of Elisha’s going up and of what he does."),
'e-jericho':dict(where="In the Jordan valley, west of the river. The text names Jericho.",persons=['Elijah','Elisha','the sons of the prophets']),
'e-jericho2':dict(where="In the Jordan valley, west of the river. The text names Jericho.",persons=['Elisha','the sons of the prophets'],
 narr="Elisha has taken up Elijah’s mantle at the Jordan (2 Kings 2:13–14), and the sons of the prophets “bowed themselves to the ground before him” (2 Kings 2:15)."),
'e-jordan':dict(where="On this map, the marker is placed on the Jordan near Jericho. The text names the river, says Elijah and Elisha “stood by Jordan,” and does not fix the point along it.",persons=['Elijah','Elisha','the sons of the prophets'],
 narr="Elisha asks for “a double portion of thy spirit” (2 Kings 2:9). The act that parted the waters for Elijah (2 Kings 2:8) parts them again for Elisha (2 Kings 2:14)."),
'e-shunem':dict(where="In the north of Israel, at the edge of the plain of Jezreel, near Jezreel. The text names Shunem.",persons=['Gehazi','a great woman'],
 narr="Elisha is at Mount Carmel when the woman comes to him (2 Kings 4:25), the mountain of scene 4."),
'e-dothan':dict(where="In the hill country of the north, north of Samaria. The text names Dothan.",persons=['the king of Syria','the king of Israel'],
 narr="A servant of the king of Syria says that “Elisha, the prophet that is in Israel, telleth the king of Israel the words that thou speakest in thy bedchamber” (2 Kings 6:12)."),
'e-samaria':dict(where="In the hill country of the north, south of Dothan. The text names Samaria.",persons=['Benhadad','the king of Israel']),
'e-damascus':dict(where="North-east of Israel, beyond Galilee and the Jordan. The text names Damascus.",persons=['Hazael','Benhadad'],
 narr="Earlier context: see Horeb (scene 7), where the LORD speaks to Elijah about Hazael (1 Kings 19:15–17)."),
})

# Acts 11:19–26 passage cards (Passage Geography map). role = what the place does in the passage; rs = short role (aria); text = where the passage speaks of it;
# says = what the passage says (a string, or a list of [verse, text]); ctx = optional; also = further layers the place belongs to. Quotes and persons are checked by chk.py.
CARDS.update({
'a11-jerusalem':dict(role='The place of the church that sends Barnabas (v. 22)',rs='the church that sent Barnabas',text='Acts 11:22',
 where='In the hill country of Judah, inland from the Mediterranean coast.',
 says='Jerusalem is named once. “The church which was in Jerusalem” hears “tidings of these things,” and they “sent forth Barnabas, that he should go as far as Antioch.” Verse 19 does not name Jerusalem: it gives the cause of the scattering as the persecution about Stephen and names no place for it.',
 persons=['Barnabas']),
'a11-phenice':dict(role='A region the scattered believers travelled as far as (v. 19)',rs='a region reached',text='Acts 11:19',
 where='On the Mediterranean coast north of the Land of Israel. On this map, the marker represents the region and sits on the coast near Tyre and Sidon; Acts 11 names no city there.',
 says='Verse 19 names Phenice with Cyprus and Antioch as the places the scattered believers “travelled as far as.” The verse says they preached the word “to none but unto the Jews only.” It does not say where in particular they preached, and it describes no event in Phenice.',
 persons=[]),
'a11-cyprus':dict(role='A region reached (v. 19), and named as where some of the men were from (v. 20)',rs='a region reached, and where some of the men were from',text='Acts 11:19–20',also=['O'],
 where='An island in the eastern Mediterranean, off the coasts of Syria and Cilicia. On this map, the marker represents the island as a whole and sits at its centre; Acts 11 names no city on Cyprus.',
 says='Verse 19 names Cyprus with Phenice and Antioch among the places the scattered believers “travelled as far as.” Verse 20 names it again: “some of them were men of Cyprus and Cyrene.” The passage names the island twice and describes no event on it.',
 persons=[]),
'a11-cyrene':dict(role='Named as where some of the men were from (v. 20); no event is described there',rs='where some of the men were from; no event described',text='Acts 11:20',
 where='On the coast of North Africa, west of Egypt and far west of the other five places. Only the With Cyrene Map View shows it.',
 says='Verse 20 says “some of them were men of Cyprus and Cyrene.” “Them” points back to the scattered believers of verse 19. The verse names Cyrene as where these men were from, and then says that “when they were come to Antioch” they spoke to the Grecians. Verse 19 does not list Cyrene among the places the believers travelled as far as, and the passage describes no event at Cyrene.',
 persons=[]),
'a11-antioch':dict(role='The central place of the passage: it appears in every one of its four movements',rs='the central place of the passage',text='Acts 11:19–26',also=['R'],
 where='In Syria, near the north-east corner of the Mediterranean, inland from the coast.',
 says=[['v. 19','Named with Phenice and Cyprus among the places the scattered believers “travelled as far as.”'],
  ['v. 20','The men of Cyprus and Cyrene, “when they were come to Antioch,” speak “unto the Grecians, preaching the Lord Jesus.”'],
  ['v. 21','“The hand of the Lord was with them: and a great number believed, and turned unto the Lord.”'],
  ['v. 22','The church in Jerusalem sends Barnabas to go “as far as Antioch.”'],
  ['vv. 23–24','Barnabas, when he came, saw “the grace of God,” was glad, and exhorted them “all, that with purpose of heart they would cleave unto the Lord”; “much people was added unto the Lord.”'],
  ['v. 26','Barnabas brings Saul “unto Antioch.” “A whole year they assembled themselves with the church, and taught much people. And the disciples were called Christians first in Antioch.”']],
 persons=['Barnabas','Saul'],
 ctx='Antioch is the one place in the passage that appears in all four of its movements. The map keeps these developments on one card because the passage gathers them at one place.'),
'a11-tarsus':dict(role='The place Barnabas goes to seek Saul (v. 25)',rs='where Barnabas goes to seek Saul',text='Acts 11:25–26',
 where='In Cilicia, on the south coast of modern Turkey, north-west of Antioch.',
 says='Verse 25 says, “Then departed Barnabas to Tarsus, for to seek Saul.” Verse 26 says that “when he had found him, he brought him unto Antioch.” The passage does not say where Saul was found, and it ends at Antioch.',
 persons=['Barnabas','Saul']),
})

# ---- MAP 9: LETTERS AND RECIPIENTS ----
CARDS.update({
'c-patmos':dict(persons=['John'],num=0,role='Setting in Revelation 1',
 where="An island in the Aegean Sea, south-west of Ephesus across the water, as the map places it. The text names the island and does not locate it by direction or distance.",
 says="John says he “was in the isle that is called Patmos, for the word of God, and for the testimony of Jesus Christ.” He was “in the Spirit on the Lord’s day,” and heard “a great voice, as of a trumpet,” saying, “What thou seest, write in a book, and send it unto the seven churches which are in Asia.”",
 churches="Revelation 1:11 names the seven churches in this order: Ephesus, Smyrna, Pergamos, Thyatira, Sardis, Philadelphia and Laodicea. Revelation 1:20 says “the seven candlesticks which thou sawest are the seven churches.” The map numbers the churches 1 to 7 in that order. Patmos is not one of the seven.",
 key='Revelation 1:9–11'),
'c-ephesus':dict(persons=[],num=1,
 where="On the western coast of Asia, the south-western city of the seven, as the map places it.",
 addr="“the angel of the church of Ephesus”",
 says="The letter opens, “These things saith he that holdeth the seven stars in his right hand, who walketh in the midst of the seven golden candlesticks.” The Lord says he knows their works, tells them what he has against them and what to do, and speaks of what will follow if they do not repent.",
 comm=["“I know thy works, and thy labour, and thy patience.”","“Thou hast tried them which say they are apostles, and are not, and hast found them liars.”","“For my name’s sake hast laboured, and hast not fainted.”","“Thou hatest the deeds of the Nicolaitanes, which I also hate.”"],
 corr=["“I have somewhat against thee, because thou hast left thy first love.”"],
 cmd=["“Remember therefore from whence thou art fallen, and repent, and do the first works.”"],
 warn=["“I will come unto thee quickly, and will remove thy candlestick out of his place, except thou repent.”"],
 prom=["“To him that overcometh will I give to eat of the tree of life, which is in the midst of the paradise of God.”"],
 key='Revelation 2:4–5'),
'c-smyrna':dict(persons=[],num=2,
 where="On the western coast of Asia, north of Ephesus, as the map places it.",
 addr="“the angel of the church in Smyrna”",
 says="The letter opens, “These things saith the first and the last, which was dead, and is alive.” The Lord says he knows their works, “tribulation, and poverty, (but thou art rich),” and “the blasphemy of them which say they are Jews, and are not, but are the synagogue of Satan.” He tells them that “the devil shall cast some of you into prison, that ye may be tried,” and that they “shall have tribulation ten days.”",
 comm=[],corr=[],
 cmd=["“Fear none of those things which thou shalt suffer.”","“Be thou faithful unto death.”"],
 warn=[],
 prom=["“I will give thee a crown of life.”","“He that overcometh shall not be hurt of the second death.”"],
 key='Revelation 2:10'),
'c-pergamos':dict(persons=[],num=3,
 where="In the north of the seven, the northernmost of the cities, as the map places it.",
 addr="“the angel of the church in Pergamos”",
 says="The letter opens, “These things saith he which hath the sharp sword with two edges.” The Lord says he knows their works and “where thou dwellest, even where Satan’s seat is,” and names Antipas as “my faithful martyr, who was slain among you.”",
 comm=["“Thou holdest fast my name, and hast not denied my faith.”"],
 corr=["“I have a few things against thee, because thou hast there them that hold the doctrine of Balaam.”","“So hast thou also them that hold the doctrine of the Nicolaitanes, which thing I hate.”"],
 cmd=["“Repent.”"],
 warn=["“Or else I will come unto thee quickly, and will fight against them with the sword of my mouth.”"],
 prom=["“To him that overcometh will I give to eat of the hidden manna, and will give him a white stone, and in the stone a new name written, which no man knoweth saving he that receiveth it.”"],
 key='Revelation 2:13–16'),
'c-thyatira':dict(persons=[],num=4,
 where="Inland, south-east of Pergamos, as the map places it.",
 addr="“the angel of the church in Thyatira”",
 says="The letter opens, “These things saith the Son of God, who hath his eyes like unto a flame of fire, and his feet are like fine brass.” The Lord speaks also “unto the rest in Thyatira, as many as have not this doctrine,” and says he will put upon them “none other burden.”",
 comm=["“I know thy works, and charity, and service, and faith, and thy patience.”","“The last to be more than the first.”"],
 corr=["“I have a few things against thee, because thou sufferest that woman Jezebel, which calleth herself a prophetess, to teach and to seduce my servants.”","“I gave her space to repent of her fornication; and she repented not.”"],
 cmd=["“That which ye have already hold fast till I come.”"],
 warn=["“I will cast her into a bed, and them that commit adultery with her into great tribulation, except they repent of their deeds.”","“I will kill her children with death.”"],
 prom=["“He that overcometh, and keepeth my works unto the end, to him will I give power over the nations.”","“I will give him the morning star.”"],
 key='Revelation 2:19–20'),
'c-sardis':dict(persons=[],num=5,
 where="Inland, east of Smyrna and south of Thyatira, as the map places it.",
 addr="“the angel of the church in Sardis”",
 says="The letter opens, “These things saith he that hath the seven Spirits of God, and the seven stars.” The Lord says he knows their works, tells them what to do, and speaks of “a few names even in Sardis.”",
 comm=["Of a few in Sardis only: “Thou hast a few names even in Sardis which have not defiled their garments; and they shall walk with me in white: for they are worthy.”"],
 corr=["“Thou hast a name that thou livest, and art dead.”","“I have not found thy works perfect before God.”"],
 cmd=["“Be watchful, and strengthen the things which remain, that are ready to die.”","“Remember therefore how thou hast received and heard, and hold fast, and repent.”"],
 warn=["“If therefore thou shalt not watch, I will come on thee as a thief, and thou shalt not know what hour I will come upon thee.”"],
 prom=["“He that overcometh, the same shall be clothed in white raiment; and I will not blot out his name out of the book of life, but I will confess his name before my Father, and before his angels.”"],
 key='Revelation 3:1–3'),
'c-philadelphia':dict(persons=[],num=6,
 where="Inland, east of Sardis, as the map places it.",
 addr="“the angel of the church in Philadelphia”",
 says="The letter opens, “These things saith he that is holy, he that is true, he that hath the key of David, he that openeth, and no man shutteth; and shutteth, and no man openeth.” The Lord says, “I have set before thee an open door, and no man can shut it,” and speaks of “them of the synagogue of Satan, which say they are Jews, and are not, but do lie.”",
 comm=["“Thou hast a little strength, and hast kept my word, and hast not denied my name.”","“Thou hast kept the word of my patience.”"],
 corr=[],
 cmd=["“Behold, I come quickly: hold that fast which thou hast, that no man take thy crown.”"],
 warn=[],
 prom=["“I will make them to come and worship before thy feet, and to know that I have loved thee.”","“I also will keep thee from the hour of temptation, which shall come upon all the world, to try them that dwell upon the earth.”","“Him that overcometh will I make a pillar in the temple of my God, and he shall go no more out.”"],
 key='Revelation 3:8–10'),
'c-laodicea':dict(persons=[],num=7,
 where="Inland, the easternmost and south-eastern of the seven, as the map places it.",
 addr="“the angel of the church of the Laodiceans”",
 says="The letter opens, “These things saith the Amen, the faithful and true witness, the beginning of the creation of God.” The Lord says he knows their works, speaks of what they say of themselves and counsels them, and says, “Behold, I stand at the door, and knock.”",
 comm=[],
 corr=["“Thou art neither cold nor hot.”","“Thou sayest, I am rich, and increased with goods, and have need of nothing; and knowest not that thou art wretched, and miserable, and poor, and blind, and naked.”","“As many as I love, I rebuke and chasten.”"],
 cmd=["“I counsel thee to buy of me gold tried in the fire, that thou mayest be rich.”","“Be zealous therefore, and repent.”"],
 warn=["“Because thou art lukewarm, and neither cold nor hot, I will spue thee out of my mouth.”"],
 prom=["“If any man hear my voice, and open the door, I will come in to him, and will sup with him, and he with me.”","“To him that overcometh will I grant to sit with me in my throne, even as I also overcame, and am set down with my Father in his throne.”"],
 key='Revelation 3:15–16'),
})
