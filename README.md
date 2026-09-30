# AI scribe edit intensity and editing profiles

Input CSV columns: `encounter date`, `ai generated section`, `clinician edited section`, `ai generated section exact string match with note`.

UMLS: place `MRCONSO.RRF` and `MRSTY.RRF` in `UMLS/` (requires a UMLS license).

```
pip install -r requirements.txt
python main.py data/example.csv
```

Outputs: `output/metrics.csv` (lexical, semantic and clinical edit intensity and editing profile per row) and `output/ewma.csv` (weekly EWMA, λ=0.75, ρ=2.3, for the three edit intensities and four editing profiles).
