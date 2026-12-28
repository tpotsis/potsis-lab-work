import sys
F='_build/03_Assessment_Criteria.md'
s=open(F).read()
N=lambda t:'['+t+']{.mark .new}'
R=[
("design criteria need to be addressed in order to establish","design criteria "+N("are needed")+" in order to establish"),
("Although the way experiments in wind tunnels are conducted has changed little during the last decades[, new questions are now posed to]{.mark} wind tunnel technology. From the team's perspective, three shortcomings limit current ABL facilities, in some cases [more than others.]{.mark} First,",
 N("The way wind tunnel experiments are conducted has changed little over the last decades, while the questions posed to them have changed considerably.")+" From the team's perspective, three shortcomings limit current ABL facilities"+N(", some more than others.")+" First,"),
("which is slow, operator-dependent and very difficult to reproduce transient non-synoptic events, such as the downbursts-like flows and gust fronts described by Fujita (1985) and Gaetano et al., (2014).",
 "which is slow and operator-dependent, and "+N("cannot easily reproduce")+" transient non-synoptic events, such as the "+N("downburst-like outflows")+" and gust fronts described by Fujita (1985) and "+N("De Gaetano et al. (2014)")+"."),
("These events are becoming more relevant in ABL flows due to the impact of climate change in terms of frequency and intensity of severe convective environments",
 "These events are becoming more relevant, "+N("since climate change is expected to increase the frequency and intensity of severe convective environments")),
("too small in order to validate","too small "+N("to validate")),
("These inspired the proposed platform.",N("These shortcomings motivate the proposed platform.")),
("first dedicated ABL facility in Québec","first dedicated ABL facility in "+N("Quebec")),
("The research program rests on four modules, as seen in Figure 1 and is based on three pillars that relate to five research themes in total.",
 N("The platform consists of four modules (Figure 1), and the research program is organized in three pillars and five research themes.")),
("(Makita (1991). Also, automated","x"),  # placeholder never matches
("Makita (1991). Also, automated roughness","Makita (1991). "+N("Automated")+" roughness"),
("this pillar can further improve the cumulative knowledge of wind engineering on how atmospheric simulation can be integrated into an automated closed loop with the experimental measurements, and on how urban heat plumes and smoke dispersion can be monitored under the same controlled incident flow conditions.",
 N("this pillar will show how atmospheric simulation can be integrated into a closed loop with the measurements, and how buoyant plumes and their dispersion can be monitored under the same controlled incident flow.")),
("making way for industrial integration.",N("which opens the way to industrial use.")),
("subject to the experimental [constraints]{.mark} such as","subject to "+N("experimental constraints, such as")),
("on a benchmark configuration already existing in the wind tunnel of a real urban configuration (Potsis et al.[,]{.mark} 2026).",
 "on "+N("the existing benchmark model of downtown Montreal")+" (Potsis et al.[,]{.mark} 2026)."),
("how the team will overcome them","how the team will "+N("mitigate")+" them"),
("**High Qualified Personnel for installation and integration**","**"+N("Highly qualified personnel")+" for installation and integration**"),
("Access to machine learning expertise through Prof.\xa0Hernandez-Garcia, who is a core academic member of Mila and an IVADO professor. Mila and Concordia can [build]{.mark} on their already existing collaboration in many projects and create opportunities for further student co-supervision and impactful project development that include machine learning experts from Mila and engineering expertise from Concordia.",
 N("Mila provides machine learning expertise through Hernandez-Garcia, a core academic member of Mila and an IVADO professor. Mila and Concordia already collaborate in many projects, and the platform will create further opportunities for student co-supervision and joint projects.")),
("remains in full operation after more than 50), and approximately five years for the GPU server,",
 "remains in full operation after more than 50)"+N(". The expected useful life of the GPU server is approximately five years,")),
("campaigns could run unattended 24 hours a day and on weekends and each campaign will conclude faster","campaigns "+N("can")+" run unattended 24 hours a day and on weekends"+N(", and each campaign can")+" conclude faster"),
("estimated at 35,000 CAD per year","estimated at "+N("\\$35,000")+" per year"),
("skills that are increasingly demanded in both research and industry but that no existing Canadian facility can provide.","skills that are increasingly demanded in both research and industry"+N(".")),
]
bad=0
for a,b in R:
    if a.startswith("(Makita"): continue
    c=s.count(a)
    if c!=1: print("COUNT",c,a[:70]); bad+=1; continue
    s=s.replace(a,b)
if bad: sys.exit(1)
open(F,'w').write(s); print("ok",len(R)-1)
