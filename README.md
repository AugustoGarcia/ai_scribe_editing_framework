# AI scribe edit intensity and editing profiles

Input CSV columns: `encounter date`, `ai generated section`, `clinician edited section`, `ai generated section exact string match with note`, `clinician edited section exact string match with note`.

The two `exact string match with note` columns are TRUE or FALSE and say whether that section was found in the final signed note, after removing non-alphanumeric characters. Editing profiles follow Figure 1 of the paper: Not Edited when the AI-generated section is found in the note; Edited (with or without clinical concept change) when the clinician-edited section is found in the note; Not Used/Alternative Workflow when neither is found.

UMLS: place `MRCONSO.RRF` and `MRSTY.RRF` in `UMLS/` (requires a UMLS license).

```
pip install -r requirements.txt
python main.py data/example.csv
```

Outputs: `output/metrics.csv` (lexical, semantic and clinical edit intensity and editing profile per row) and `output/ewma.csv` (weekly EWMA, λ=0.75, ρ=2.3, eight warm-up weeks, for the three edit intensities and four editing profiles).
