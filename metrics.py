from Levenshtein import distance
from bert_score import BERTScorer
from transformers import AutoConfig
from config import BERTSCORE_MODEL, WCCC, WOCC, NOTED, NOTUSED
from umls import change_count

def lexical(draft, final):
    d = distance(draft, final)
    return 2 * d / (len(draft) + len(final) + d)


def semantic(drafts, finals):
    scorer = BERTScorer(model_type=BERTSCORE_MODEL, num_layers=AutoConfig.from_pretrained(BERTSCORE_MODEL).num_hidden_layers,
                        use_fast_tokenizer=True, rescale_with_baseline=False)
    return 1 - scorer.score(list(finals), list(drafts))[2].cpu().numpy()

def clinical(draft, final):
    return change_count(draft, final)

def alnum(s):
    return "".join(ch for ch in s if ch.isalnum())

def profile(draft, final, match, final_match, ccc):
    # match: the AI-generated section was found in the final note
    # final_match: the clinician-edited section was found in the final note
    if match or (final_match and alnum(draft) == alnum(final)):
        return NOTED
    if not final or not final_match:
        return NOTUSED
    return WCCC if ccc >= 1 else WOCC
