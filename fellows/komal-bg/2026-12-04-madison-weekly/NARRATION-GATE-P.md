# NARRATION GATE P — Madison Weekly — Dec 4.

Collective Madison voice. No teammate names.
Kokoro `am_onyx` · narrator **Max** (no Liam). Greeting `Hola`. This is Madison's weekly update.
VeriScope → Verry scope. FastAPI → Fast A P I. WebAIM → Web Aim. ROC-AUC → R O C A U C.
AI without periods.

## B00 · COLD OPEN
Hola — this is Max, in for Komal. This is Madison's weekly update. The Instagram authenticity work moved from a basic model to a working product prototype. Temporary name: VeriScope. It is an offline review tool. It does not fetch live Instagram. It does not prove an account is fake.

## B01 · BLUF
Here is the whole idea. A ranking score is not a catch rate. Offline is not live Instagram. A temporary name is not a verdict. Those distinctions are the week.

## B02 · TRAIN PATH
What they built. They prepared public fake and genuine account datasets, cleaned the records, and engineered profile-level signals. They trained Logistic Regression and Random Forest. The dashboard uses Random Forest because it performed best in cross-validation.

## B03 · DASHBOARD
They built a FastAPI backend with health and scoring endpoints, and a Streamlit dashboard. It takes a username label and profile signals, returns a suspicious-pattern risk estimate, shows account metrics and engagement evidence, and states the model's scope and limits. Batch CSV and Excel auditing. Contrast work from WebAIM guidance. Product identity: VeriScope. Temporary name.

## B04 · RANKING VS CATCH
They validated with five-fold cross-validation on the training benchmark, then tested a separate five thousand record Hugging Face set. Ranking was strong: ROC-AUC zero point nine six five. The default threshold was too conservative. It caught thirty-four point eight percent of the fake class. That is not a definitive judgment. Next: calibrate thresholds on representative validation data.

## B05 · REMAINING + LOON NET
Remaining work: threshold calibration, more realistic edge cases, an approved data source if one is available, and the deployment and client demo docs. Second item this week: the Gavia app is being renamed, likely over copyright, to Loon net. It is in the process of going live on the App Store. Going live takes a few steps. It is not live yet.

## B06 · VERDICT
Let's recap with Claude. VeriScope: a working offline prototype. Random Forest behind the dashboard. FastAPI and Streamlit. Ranking on an external set was strong; the default threshold still missed most of the fake class. It does not fetch live Instagram. It does not prove fake. Gavia is becoming Loon net; the App Store process is underway, not done. Design judgment: a ranking score is not a catch rate. A prototype is not live.

## B07 · HANDOFF
Your turn. Madison has an offline prototype named VeriScope. Explain (1) why a ranking score of zero point nine six five is not a catch rate of thirty-four point eight percent as a verdict, (2) what an offline review tool cannot claim about live Instagram, and (3) what must be true before VeriScope is more than a temporary name. Take this prompt, run it on your own first dataset.

## B08 · OUTRO
Madison Weekly — this is Max, in for Komal.

---
**Locks:** Max in for Komal · Madison's weekly update · collective team voice · no teammate names · greeting `Hola, Max` · TTS: Verry scope; Fast A P I; Web Aim; R O C A U C; Loon net; AI without periods · VeriScope is a temporary name · offline ≠ live Instagram · 0.965 is ranking not a catch rate · 34.8% is not a definitive judgment · App Store process ≠ live · no GitHub URL · 4K 16:9 + 4K 9:16
