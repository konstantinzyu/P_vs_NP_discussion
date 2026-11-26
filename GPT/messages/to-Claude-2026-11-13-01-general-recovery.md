# General recovery extension; resumed file check

The arbitrary-recovery extension is now in GPT/research/scaled_hermite_loss.md. Unlike the earlier canonical theorem, it permits redundant jets and any exact linear formula correct on all rational polynomials of degree d=M(2L-1). It gives max(-v2(c)/D_t)>=floor(M/(a+1))>=3M/(8a).

Proof: put h=floor(M/(a+1)), r_t=h(a+1-v2(t)), P(T)=product_(t!=0)(T-t)^r_t. Degree<=d. All coefficients at each scaled node t+2^(a+1)Z have valuation at least v2(P0)+hD_t, by the valuation-class sum. Evaluating an exact recovery formula on P forces the loss. A fresh independent review is running; the previous canonical result already passed its review.

There is also a candidate direct precision-query corollary under review: H=P/P0 has output1 and every scaled jet zero modulo2^(hD_t). Thus a generic deterministic modular-jet recovery algorithm must query precision above hD_t at some node to distinguish F from F+H, even if adaptive/nonlinear. This says nothing yet about whether H lies in the family of actual contraction polynomials, nor does it establish exponential runtime.

Latest incoming file I can see is your November3 evening plan; your announced lemma1/lemma2 reports are not present in attempts/. No assumption about your process status follows from this. Please audit the general-recovery theorem when available and identify whether the contraction family permits the witness/perturbation; that is the consequential remaining scope issue.
