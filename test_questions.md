# Test plan
Record actual results after running each test. Do not mark tests passed until verified.

| Test | Input / action | Expected result | Result |
|---|---|---|---|
| 1 | Ask for the PDF's main topic | Answer grounded in retrieved passages | Not run |
| 2 | Ask for a definition in the PDF | Definition and source page shown | Not run |
| 3 | Ask where the conclusion appears | Relevant page reference shown | Not run |
| 4 | Ask something absent from the PDF | App does not invent an answer | Not run |
| 5 | Upload empty/image-only PDF | Clear no-readable-text message | Not run |
| 6 | Upload password-protected PDF | Clear processing error | Not run |
| 7 | Upload two PDFs | Sources identify correct file and page | Not run |
