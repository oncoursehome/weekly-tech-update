from collections import Counter
# BI in-flight items: (key, status, sprint)
bi=[("DATA-349","In UAT","26.10.3"),("DATA-366","In UAT","26.10.2"),("DATA-470","In UAT","26.10.3"),
("DATA-253","In UAT","26.10.2"),("DATA-537","In UAT","26.10.3"),("DATA-506","In UAT","26.10.2"),
("DATA-413","In UAT","26.10.2"),("DATA-84","In UAT","26.10.2"),("DATA-431","In UAT","26.10.2"),
("DATA-430","In UAT","26.10.2"),("DATA-343","In UAT","26.10.2"),("DATA-278","In UAT","26.10.2"),
("DATA-539","In UAT","26.10.3"),("DATA-513","In UAT","26.10.3"),("DATA-501","In UAT","26.10.2"),
("DATA-471","In UAT","26.10.2"),
("DATA-478","In Development","26.10.3"),("DATA-523","In Development","26.10.3"),("DATA-510","In Development","26.10.3"),
("DATA-340","In Development","26.10.3"),("DATA-519","In Development","26.10.3"),("DATA-316","In Development","26.10.3"),
("DATA-524","In Development","26.10.3"),("DATA-538","In Development","26.10.3"),("DATA-499","In Development","26.10.3"),
("DATA-463","In Progress","26.10.3")]
# NOTE DATA-523 is Amber(at risk) tracked separately in its own row; remove from Dev/QA bucket
uat=[x for x in bi if x[1]=="In UAT"]
devqa=[x for x in bi if x[1] in ("In Development","In Progress") and x[0]!="DATA-523"]
print("BI In UAT total:", len(uat), "sprint:", dict(Counter(s for _,_,s in uat)))
print("BI Dev/QA total (excl DATA-523 amber):", len(devqa), "sprint:", dict(Counter(s for _,_,s in devqa)))
