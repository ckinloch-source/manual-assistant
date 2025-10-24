# 🧾 Manual Assistant Testing Checklist

Use this checklist to validate the model’s behaviour before scaling up to the full manual.

| ✅ | Area | What to Test | Expected Outcome |
|----|------|---------------|------------------|
| ☐ | **Retrieval sanity** | Ask a question that appears *verbatim* in the test pages. | Returns correct page(s) and coherent answer. |
| ☐ | **Negation accuracy** | Try “non-consensual”, “not”, “without”, “not uncommon”. | Output respects the negative sense (no meaning reversal). |
| ☐ | **Pagination integrity** | Check reported `page_x` matches actual PDF pages. | Page numbers line up consistently. |
| ☐ | **Error handling** | Enter empty or malformed queries. | Program handles gracefully (no crash). |
| ☐ | **Hallucination control** | Ask about something *not* in the manual. | Model says it’s not covered, doesn’t invent. |
| ☐ | **Summarisation accuracy** | Compare model’s summary vs manual text. | Key meaning and qualifiers preserved. |
| ☐ | **Edge terminology** | Test legal/technical phrases. | Meaning remains precise and accurate. |
| ☐ | **Consistency** | Rephrase same question multiple ways. | Equivalent answers across phrasings. |
| ☐ | **Response time** | Observe query latency. | Acceptable speed for interactive use. |
| ☐ | **Embedding size** | Review `chunk_size` and overlap. | Each chunk ≈ 500–1000 tokens; no gaps. |
| ☐ | **Token cost** | Estimate via OpenAI dashboard or `tiktoken`. | Understand cost before scaling up. |
| ☐ | **Index persistence** | Delete/rebuild `faiss_index`. | Loads cleanly; no corruption. |

---

## 💬 Confidence Disclaimer

Include this in your `query.py` output:

```
⚠️ Disclaimer: This answer is based only on the sections of the manual retrieved by the system.
It may not represent the full context or meaning of the original document.
```

---

### Notes
- Run these tests before loading the full manual.
- Keep a log of any unexpected outputs or language inversions.
- Adjust `chunk_size`, temperature, and negation prompts based on findings.
