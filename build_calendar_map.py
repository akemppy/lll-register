# -*- coding: utf-8 -*-
# Canonical church-calendar days, in church-year order.
# Each entry: (canonical id, display name, season, [raw strings from the register])
CAL=[
 ("adv1","1st Sunday in Advent","Advent",["1st in Advent"]),
 ("adv2","2nd Sunday in Advent","Advent",["2nd in Advent"]),
 ("adv3","3rd Sunday in Advent","Advent",["3rd in Advent","3rd after Advent"]),
 ("adv4","4th Sunday in Advent","Advent",["4th in Advent"]),

 ("xmas","Christmas Day","Christmas",["Christmas Day"]),
 ("xmas2","2nd Christmas Day","Christmas",["2nd Christmas Day","2nd Christmas D"]),
 ("steph","St Stephen's Day","Christmas",["St Stephen’s Day"]),
 ("sunxmas","Sunday after Christmas","Christmas",["Sunday after Christmas","1st after Christmas"]),
 ("newyear","New Year's Day","Christmas",["New Year’s Day"]),
 ("sunny","Sunday after New Year","Christmas",
   ["Sunday after New Year","Sunday after New Year’s Day","1st after New Year"]),

 ("epiph","Epiphany","Epiphany",["Epiphany"]),
 ("ep1","1st after Epiphany","Epiphany",["1st after Epiphany"]),
 ("ep2","2nd after Epiphany","Epiphany",["2nd after Epiphany","2nd after Ephiphany"]),
 ("ep3","3rd after Epiphany","Epiphany",["3rd after Epiphany"]),
 ("ep4","4th after Epiphany","Epiphany",["4th after Epiphany"]),
 ("ep5","5th after Epiphany","Epiphany",["5th after Epiphany"]),

 ("septu","Septuagesima","Pre-Lent",["Septuagesima"]),
 ("sexa","Sexagesima","Pre-Lent",["Sexagesima"]),
 ("shrove","Shrove Sunday","Pre-Lent",["Shrove","Shrove Sunday"]),

 ("lent1","1st Sunday in Lent","Lent",["1st in Lent"]),
 ("lent2","2nd Sunday in Lent","Lent",["2nd in Lent"]),
 ("lent3","3rd Sunday in Lent","Lent",["3rd in Lent"]),
 ("midlent","Mid-Lent Sunday","Lent",["Mid-Lent Sunday"]),
 ("midlent2","2nd in Mid-Lent","Lent",["2nd in Mid-Lent"]),
 ("lent5","5th Sunday in Lent","Lent",["5th in Lent"]),
 ("palm","Palm Sunday","Lent",["Palm Sunday"]),
 ("holythu","Holy Thursday","Lent",["Holy Thursday"]),
 ("goodfri","Good Friday","Lent",["Good Friday"]),

 ("easter","Easter Sunday","Easter",["Easter Sunday","Easter"]),
 ("easter2","2nd Easter Day","Easter",["2nd Easter Day"]),
 ("ea1","1st after Easter","Easter",["1st after Easter"]),
 ("ea2","2nd after Easter","Easter",["2nd after Easter"]),
 ("ea3","3rd after Easter","Easter",["3rd after Easter"]),
 ("ea4","4th after Easter","Easter",["4th after Easter"]),
 ("ea5","5th after Easter","Easter",["5th after Easter"]),
 ("ea6","6th after Easter","Easter",["6th after Easter"]),
 ("ascen","Ascension Day","Easter",["Ascension Day"]),

 ("pent","Pentecost","Pentecost",["Pentecost"]),
 ("pent2","2nd Day of Pentecost","Pentecost",["2nd Pentecost Day","2nd Day of Pentecost"]),
 ("trin","Trinity Sunday","Pentecost",["Trinity","Holy Trinity","Trinity Day"]),
]
for i in range(1,28):
    suf={1:"st",2:"nd",3:"rd"}.get(i if i<20 else i%10,"th")
    if 11<=i<=13: suf="th"
    CAL.append(("tr%d"%i,"%d%s after Trinity"%(i,suf),"After Trinity",["%d%s after Trinity"%(i,suf)]))
CAL += [
 ("judge","Judgement Sunday","After Trinity",["Judgement Sunday"]),

 ("candle","Candlemas","Feast days",["Candlemas","Candlemass"]),
 ("mary","Mary's Day","Feast days",["Mary’s Day"]),
 ("annun","Day of Annunciation","Feast days",["Day of Annunciation"]),
 ("johnb","St John the Baptist Day","Feast days",["St John the Baptist Day","John the Baptist Day"]),
 ("michael","St Michael's Day","Feast days",["St Michael’s Day","St Michaels Day"]),
 ("allsaints","All Saints Day","Feast days",["All Saints Day"]),

 ("rog1","1st Rogation Day","Rogation and prayer days",["1st Rogation Day"]),
 ("rog2","2nd Rogation Day","Rogation and prayer days",["2nd Rogation Day"]),
 ("rog3","3rd Rogation Day","Rogation and prayer days",["3rd Rogation Day"]),
 ("rog4","4th Rogation Day","Rogation and prayer days",["4th Rogation Day"]),
 ("rog","Rogation Day (unspecified)","Rogation and prayer days",["Rogation Day"]),
 ("pray1","1st Prayer Day","Rogation and prayer days",["1st Prayer Day"]),
 ("pray","Prayer Day (unspecified)","Rogation and prayer days",["Prayer Day"]),

 ("comm","Communion Sermon","Other occasions",["Communion Sermon"]),
 ("confirm","Confirmation Sermon","Other occasions",["Confirmation Sermon"]),
 ("reading","Reading Examination","Other occasions",["Reading Examination"]),
 ("exam","Examination Sermon","Other occasions",["Examination Sermon"]),
 ("inspect","Inspection Sermon","Other occasions",["Inspection Sermon"]),
 ("visit","Visitation Sermon","Other occasions",["Visitation Sermon"]),
 ("litig","Litigation Sermon","Other occasions",["Litigation Sermon"]),
 ("vittangi","Vittangi Dedication","Other occasions",["Vittangi Dedication"]),
 ("partial","Sermon (partial)","Other occasions",["Sermon (partial)"]),
 ("excerpt","Sermon Excerpt","Other occasions",["Sermon Excerpt"]),
]
RAW2ID={}
for cid,name,season,raws in CAL:
    for r in raws:
        assert r not in RAW2ID, "duplicate raw: "+r
        RAW2ID[r]=cid
