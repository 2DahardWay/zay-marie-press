"""Writes extra2.json: the seven occult/esoteric groups added 2026-12-16 (publisher's text, nine fields trimmed to the page's eight rows)."""
import json
G=[
("Astrology & Horoscopes","Western, Vedic and Chinese astrological systems; no single organization",[
"Ancient Babylonian/Mesopotamian origins (2nd millennium BC), systematized in Hellenistic Greece (Ptolemy's Tetrabiblos, 2nd century AD), alongside distinct Vedic (Indian) and Chinese systems. No single modern founder.",
"No single sacred text; relies on ephemerides, natal birth charts, zodiacal systems (Western tropical, Vedic sidereal, Chinese lunar), and writings by modern astrologers (e.g., Alan Leo, Dane Rudhyar).",
"Varies among practitioners (pantheistic cosmic intelligence, impersonal fate, or polytheistic planetary deities); generally replaces a sovereign personal Creator with celestial determinism.",
"Not recognized as the divine Son of God or Savior; occasionally viewed by New Age astrologers merely as a symbolic teacher of the \"Piscean Age\" now giving way to the \"Age of Aquarius.\"",
"Rejected as a divine person; replaced by cosmic energy, planetary vibrations, or spirit guides contacted through divination.",
"No biblical concept of sin or salvation; personal fulfillment and harmony are sought by aligning one's decisions with planetary positions, natal charts, horary/mundane astrology, and cosmic cycles.",
"No unified doctrine; many modern astrologers hold to reincarnation, karmic evolution, or absorption into cosmic consciousness.",
"Casting natal birth charts, newspaper/personal horoscopes, relationship synastry, and divination. Biblical Contrast: Explicitly condemned throughout Scripture as occult divination and stargazing (Deut. 18:10–14; Isa. 47:13–14; Jer. 10:2)."]),
("Santería","Regla de Ocha / Lucúmí; Afro-Cuban religion",[
"No single founder. Developed in Cuba (16th–19th centuries) by enslaved Yoruba people from southwestern Nigeria who syncretized traditional Yoruba religion (Regla de Ocha / Lucúmí) with Roman Catholic saints; spread to the U.S. after the 1959 Cuban Revolution.",
"No sacred scripture; transmitted through oral traditions, ritual divination systems (Diloggún cowrie shells and Ifá), and descriptive ethnographic works such as Lydia Cabrera's El Monte (1954).",
"Animistic and polytheistic: acknowledges a distant creator god (Olofi or Olodumare) who is approached through dozens of lesser capricious spirits (orishas, syncretized with Catholic saints) and ancestral spirits.",
"Syncretized with the creator deity Olofi or treated as one spiritual figure among many; denied as the unique, incarnate God-Man and sole Mediator (1 Tim. 2:5).",
"Not recognized as the third person of the Trinity; replaced by ashé (a neutral cosmic energy/power) and possession by orishas or spirits of the dead.",
"No biblical atonement or salvation from sin; practitioners seek earthly protection, health, luck, and problem-solving by placating orishas through divination, initiation (asiento), animal sacrifices, and ritual offerings.",
"Teaches reincarnation and ancestral spirit veneration; deceased ancestors become spirits that must be honored and consulted by the living.",
"Spirit possession during drumming ceremonies, animal sacrifices (chickens, goats), cowrie-shell divination, sacred stones (otanes), talismans, and botánicas (supply shops); related to Abakuá, Palo Mayombe, Candomblé, and Macumba."]),
("The Church of Satan / Satanism","The Church of Satan and related Satanic groups",[
"Anton Szandor LaVey (1930–1997), founded April 30, 1966, in San Francisco, California. Spawned offshoots such as Michael Aquino's Temple of Set (1975) and numerous self-styled Satanic groups.",
"The Satanic Bible (1969), The Satanic Rituals (1972), and The Satanic Witch (1971) by Anton LaVey; follows the \"Nine Satanic Statements.\"",
"Atheistic/materialistic (LaVeyan Satanism) or demonic/theistic (Temple of Set): LaVeyan Satanism views \"God\" as an impersonal balancing force of nature and exalts each individual human as their own god; Satan is treated as a symbol of carnal pride, indulgence, and rebellion against Christianity.",
"Rejected entirely as either a mythical invention or a weak failure; LaVeyan Satanism explicitly opposes Christian ethics (\"turning the other cheek\") and demands vengeance instead.",
"Completely rejected; recognized neither as God nor as a spiritual force.",
"Denies sin, guilt, and any need for salvation; teaches self-indulgence, carnal gratification, ego exaltation, and living for the present physical life.",
"Teaches that there is no afterlife beyond physical death (though theistic offshoots like the Temple of Set pursue individual immortality of consciousness).",
"Ritual magic (\"psychodrama\") blending Gnostic, Kabbalistic, and Hermetic elements; blasphemous ceremonies (\"black mass\"); highest holidays are one's own birthday, Walpurgisnacht (April 30), and Halloween (October 31)."]),
("Eckankar","Religion of the Light and Sound of God",[
"Paul Twitchell (1908–1971), founded in 1965 in San Diego, California; current headquarters (\"Temple of Eck\") in Chanhassen, Minnesota, led by Harold Klemp (\"Living Eck Master\").",
"The Shariyat-Ki-Sugmad (1970, considered sacred scripture), The Tiger's Fang (1967), Eckankar: The Key to Secret Worlds (1969), and The Flute of God (1970) by Paul Twitchell, plus writings by Harold Klemp.",
"Panentheistic/impersonal: God is a formless essence of light and sound called the Sugmad (neither masculine nor feminine), from which flows an audible life current called the Eck. Rejects the Trinity.",
"Denied deity and unique saviorhood; Twitchell's writings inconsistently portray Jesus either as merely \"the ECK Master in Judea\" or dismiss the biblical Father/Jesus as \"Kal Niranjan\" (the Devil/king of the lower worlds).",
"Redefined as an impersonal cosmic energy current (\"the Eck\" or \"Audible Life Stream\") rather than a divine person.",
"No blood atonement or salvation by grace; spiritual liberation (\"enlightenment\" or union with the Sugmad) is achieved through initiations under the Living Eck Master and daily spiritual exercises (\"Soul Travel\" and chanting \"HU\").",
"Repeated reincarnation through karma until the soul masters \"Soul Travel\" and returns permanently to the Sugmad.",
"Out-of-body \"Soul Travel\" to meet dead Eck Masters on higher planes; chanting \"HU\" as a secret love-song to God; related offshoots include MSIA (John-Roger Hinkins), Insight Seminars, and MasterPath."]),
("Voodoo","Haitian Vodou and related West African–derived traditions",[
"No single founder. Originated among West African Fon and Ewe peoples (vodun, meaning \"spirit/deity\"), brought by enslaved Africans to colonial Haiti (17th–18th centuries), and entered the U.S. after the 1804 Haitian Revolution (centered in New Orleans, Miami, and New York).",
"No sacred scriptures; beliefs and rituals are preserved orally and vary by local temple (hounfour) and priesthood (houngan priest / mambo priestess).",
"Animistic/polytheistic syncretism: acknowledges a distant creator god (Bondye, from French Bon Dieu), but worship focuses on appeasing hundreds of capricious spirits (lwa / loa, such as Ezili and Dambala), often blended with Roman Catholic saints, plus ancestral twins (lemarasa) and spirits of the dead (lemò).",
"Not recognized as divine Lord and Savior; Catholic iconography of Jesus and the saints is syncretized as outward masks for African lwa spirits.",
"Absent as a biblical person; replaced by spirit possession (\"mounting\") where lwa spirits possess dancing worshipers during drum rituals.",
"No biblical concept of sin, grace, or eternal salvation; adherents seek spiritual protection, healing, luck, and power over enemies by serving and appeasing the lwa through rituals, offerings, and magic.",
"Dual-soul belief: one part of the soul goes to Bondye, while another goes to Gine (an African spiritual homeland beneath the waters) or undergoes reincarnation; improper burial risks spiritual entrapment.",
"Ritual drumming and spirit possession, animal sacrifices, food/drink offerings at cemeteries, tracing sacred vèvè symbols, charms/amulets (gris-gris), and sorcery (divided between benign Rada rites and black-magic Petro rites; distinct from Southern U.S. folk hoodoo)."]),
("Anthroposophy","The Anthroposophical Society; Waldorf and related institutions",[
"Rudolf Steiner (1861–1925), Austrian occultist and former German General Secretary of the Theosophical Society, founded the Anthroposophical Society in 1912 in Germany; world headquarters at the Goetheanum in Dornach, Switzerland.",
"Over 33 books and 6,000 lectures by Rudolf Steiner—including The Philosophy of Freedom (1894), Christianity as Mystical Fact (1902), and An Outline of Occult Science (1910)—treated as authoritative spiritual science.",
"Esoteric/monistic evolutionism: pays little attention to a personal biblical Creator, focusing instead on spiritual hierarchies, cosmic evolution, and awakening latent divine consciousness within humanity.",
"Denies the biblical incarnation; Steiner taught there were two separate Jesus boys (one from Solomon's line, one from Nathan's line) into whom a cosmic \"Christ-essence\" descended at baptism for three years, claiming Jesus's physical blood did not atone for sin but flowed into the earth to energize cosmic evolution.",
"Redefined as higher spiritual consciousness awakened through occult meditation rather than a distinct person of the Trinity.",
"Rejects sin and substitutionary atonement; humanity achieves spiritual ascent across multiple lifetimes through karma, reincarnation, and occult meditation (\"spiritual science\") to awaken the \"Christ-essence\" within.",
"The soul passes through spiritual realms between lives and repeatedly reincarnates to evolve spiritually.",
"Occult meditation to develop clairvoyance, mediumship, and astral projection; operates Waldorf Schools, Weleda personal/healthcare products, biodynamic farming, Camphill communities, curative eurythmy dance, and The Christian Community (an occult liturgical church)."]),
("Rosicrucianism (AMORC)","Ancient Mystical Order Rosae Crucis and related orders",[
"Mythically traced to legendary 14th-century figure \"Christian Rosenkreuz\" and 17th-century German manifestos (Johann Valentin Andreae, 1614); the largest modern body, the Ancient Mystical Order Rosae Crucis (AMORC), was founded in 1915 by H. Spencer Lewis (1883–1939) in New York (headquartered in San Jose, California).",
"Mastery of Life, The Mystical Life of Jesus (1929), The Secret Doctrines of Jesus (1937), and Mansions of the Soul (1930) by H. Spencer Lewis, plus secret graduated \"monographs\" mailed exclusively to initiated lodge members.",
"Pantheistic/syncretistic: views God as the impersonal \"Cosmic\" or universal intelligence permeating nature and human consciousness, accessed through ancient Egyptian/Hermetic mystery wisdom rather than biblical revelation.",
"Denies His unique deity, virgin birth, and vicarious atonement; portrays Jesus merely as an advanced human initiate and \"Great Master\" trained in secret Egyptian and Essene mystery schools.",
"Rejected as a personal member of the Trinity; replaced by \"Cosmic Consciousness\" and psychic vibrations.",
"Rejects biblical sin and grace; teaches \"mastery of the self\" through secret lodge degrees, psychic visualization, mental alchemy, and reincarnational karma to attain \"Cosmic Consciousness.\"",
"The soul enters the \"Cosmic\" plane between incarnations and undergoes repeated reincarnation until spiritual perfection is achieved.",
"Secret lodge initiations, degrees, and rituals (including black-mask ceremonies in the affiliated Traditional Martinist Order); practices telepathy, telekinesis, astral projection, scrying/mirrors, incense, and candles; operates the Rosicrucian Egyptian Museum in San Jose."]),
]
out=[{'name':n,'org':o,'fam':'o','cells':c} for n,o,c in G]
assert len(out)==7 and all(len(g['cells'])==8 for g in out)
json.dump(out,open('build-tools/cults-world-religions/extra2.json','w'),ensure_ascii=False,indent=1);print('ok')
