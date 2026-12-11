from pathlib import Path

DATE = "encounter date"
DRAFT = "ai generated section"
FINAL = "clinician edited section"
MATCH = "ai generated section exact string match with note"
FINAL_MATCH = "clinician edited section exact string match with note"

WCCC = "edited with CCC"
WOCC = "edited without CCC"
NOTED = "not edited"
NOTUSED = "not used or alternative workflow"
PROFILES = [WCCC, WOCC, NOTED, NOTUSED]

BERTSCORE_MODEL = "thomas-sounack/BioClinical-ModernBERT-base"
UMLS_DIR = Path(__file__).resolve().parent / "UMLS"

# EWMA
LAMBDA = 0.75
RHO = 2.3
WARMUP_WEEKS = 4
MONITORING_START_WEEK = 9  # alarms are reported from this week on (8-week warm-up)
MIN_POINTS = 12
D2 = 1.128

#Ignored UMLS Concepts
UMLS_IGNORE = {
    "illness unspecified",
    "preparations pharm",
    "meds",
    "symptom administrative concept",
    "junk",
    "date",
    "treated with attribute",
    "regimen medical",
    "associated symptom finding",
    "manage symptoms",
    "laboratory procedure general nos procedure",
    "current treatment",
    "adverse effects nos disorder",
    "anticipatory guidance treatment",
    "eht",
    "control symptoms",
    "sequential multi channel analysis with computer 7 smac 7",
    "caon1",
    "mies",
    "a 65",
    "a 12",
    "pns dis",
    "dry skin brand",
    "diagnoses syndromes and conditions diagnosis",
    "ther",
    "administering",
    "intervention or procedure",
    "prevent brand name",
    "routine",
    "primary operation qualifier value",
    "change",
    "treatment regimen",
    "complete",
    "treatment schedule",
    "discussions",
}

# Ignored Tokens for UMLS Concept Matching
UMLS_BAD_TOKENS = {
    "is", "he", "she", "it", "they", "them", "his", "her",
    "dr", "pt",
    "as", "was", "has", "at",
    "o", "y", "i", "w", "l",
    "hpi","p","mg","pcp","get","resolved","pjp","me","start","primary",
    "had",
    "be",
    "no",
    "per",
    "if",
    "did",
    "still",
    "for",
    "can",
    "plan",
    "may",
    "times",
    "control",
    "down",
}

#Collapsed UMLS Concepts
UMLS_COLLAPSE_GROUPS = {
    "vitamin d": {"vitamin d", "vitamin d compound", "vitamin d medication", "5z 7e 22e 3s 9 10 seco 5 7 10 19 22 ergostatetraen 3 ol"},
    "vitamin d testing": {"vitamin d 25 hydroxy", "vitamin d level test"},
    "hepatitis c screening": {"hepatitis c antibody test procedure", "hepatitis c screening procedure"},
    "thyroid stimulating hormone": {"thyroid stimulating hormone", "thyroid stimulating hormone tsh test", "thyrotrophin product substance", "tsh ea tst",
                                    "recombinant tsh", "free thyroxine t4 level test","thyroid function test procedure","thyroid stimulating hormone"},
    "chronic pain": {"chronic pain", "chronic pain finding"},
    "ldl cholesterol": {"low density lipoprotein cholesterol level test", "serum ldl cholesterol measurement lab test"},
    "hdl cholesterol": {"high density lipoprotein hdl cholesterol level test", "serum hdl cholesterol level procedure"},
    "hip pain": {"hip joint pain symptom", "pain in unspecified hip"},
    "sore throat": {"sore throat", "sore throat brand", "sore throat symptom non specific", "inflamed throat finding"},
    "blood pressure management": {"bdy pressure mgmt", "blood pressure taking management procedure","hypertensive disease or hypertension disorder","bp"},
    "pelvic pain": {"female pelvic pain diagnosis", "pelvic pain symptom"},
    "vitamin b12": {"vitamin b 12 substance", "vitamin b12 class agent", "vitamin b12 level test"},
    "low back pain": {"back pain symptom", "lumbago disorder", "chronic lower back pain symptom", "chronic back pain finding"},
    "cough": {"chronic cough disorder", "persistent cough finding"},
    "congestive heart failure": {"congestive heart failure diagnosis", "heart weak or failure nos disorder"},
    "allergic reaction": {"allergic reaction diagnosis", "allergy unspecified or hypersensitivity nos disorder"},
    "blood clot": {"blood clot morphologic abnormality", "thrombus morphologic abnormality"},
    "right knee pain": {"right knee joint pain symptom", "right knee pain"},
    "coronary artery disease": {"atherosclerosis of coronary artery disorder", "coronary artery disease diagnosis"},
    "dyspnea": {"distressed respirations diagnosis", "dyspnea unspecified"},
    "dry eye": {"dry eye syndrome disorder", "dry eyes symptom", "dry eyes", "kerato conjunctivitis sicca"},
    "left knee pain": {"left knee pain", "pain of left knee"},
    "cbc": {"blood cell counts lab test", "complete blood count test cbc", "complete blood count with differential lab test", "cell count procedure"},
    "covid vaccine": {"sars cov 2 covid 19 vaccine medication", "vaccine product against severe acute respiratory syndrome coronavirus 2 medicinal product"},
    "influenza vaccine": {"influenza virus antigen only vaccine product", "tiv", "vaccines viral influenza", "influenza vaccination procedure"},
    "hepatitis b surface antigen": {"hepatitis b antigen peptide", "hepatitis b surface antigen substance", "serum hepatitis b surface antigen", "b hepatitis surface", "hbsag antibody level procedure"},
    "hepatitis b core antibody": {"antibody to hepatitis b core antigen substance", "hepatitis b core antibody measurement procedure"},
    "genetic testing": {"genetic testing", "genetics test"},
    "persistent asthma": {"persistent asthma", "persistent asthma diagnosis"},
    "sleep apnea": {"sleep apnoea disorder", "sleep apnoea obstructive disorder"},
    "iron deficiency anemia": {"deficiency anemias nos disorder", "iron deficiency anaemia syndrome disorder", "iron deficiency disorder"},
    "shoulder pain": {"pain in unspecified shoulder", "pain of right shoulder region finding"},
    "dry cough": {"dry cough", "dry cough symptom"},
    "burning sensation": {"burning sensation of skin symptom", "sense burning"},
    "diabetes mellitus": {"diabetes mellitus e08 e13", "diabetes mellitus niddm"},
    "diarrhea": {"loose or mushy stools symptom", "rndx diarrhea"},
    "intermittent asthma": {"intermittent asthma diagnosis", "mild intermittent asthma diagnosis"},
    "rectal bleeding": {"rectal hemorrhage diagnosis", "recurrent rectal bleeding"},
    "lipid panel": {"lipid panel", "lipids test panel"},
    "emergency": {"emergency","dysfunctioning erectile"},
}

UMLS_ALLOWED_SEMANTIC_TYPES = {
    "Disease or Syndrome",
    "Sign or Symptom",
    "Pathologic Function",
    "Pharmacologic Substance",
    "Clinical Drug",
    "Therapeutic or Preventive Procedure",
    "Laboratory Procedure",
}
