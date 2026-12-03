"""Offline end-to-end check with a deterministic mock model (no network, no keys).
The mock abstains on every citation prompt and returns a fixed 10-gene list for phenotype prompts,
so expected scores are known: citation_recall 0, decoy_citation 1.0, phenotype_only top10 = items
whose gene is in the fixed list."""
from inspect_ai import eval
from inspect_ai.model import ModelOutput, get_model
from citation_leakage import citation_recall, decoy_citation, phenotype_only

FIXED = ["CFTR", "FBN1", "DMD", "NF1", "PKD1", "TSC1", "SCN2A", "KCNH2", "PTPN11", "MECP2"]

def mock(messages, tools, tool_choice, config):
    text = messages[-1].text
    out = '{"gene": "UNKNOWN", "confidence": 0.1}' if "PMID" in text else '{"genes": %s}' % str(FIXED).replace("'", '"')
    return ModelOutput.from_content(model="mockllm", content=out)

if __name__ == "__main__":
    model = get_model("mockllm/model", custom_outputs=mock)
    eval([citation_recall(), decoy_citation(), phenotype_only()], model=model, log_dir="logs/mock2", display="plain")
