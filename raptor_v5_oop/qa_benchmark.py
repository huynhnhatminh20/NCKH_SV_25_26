"""QA benchmark extracted from notebook cell_25."""

QA_BENCHMARK_V2 = [

    # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
    # THEMATIC QUESTIONS (30) â€” cáº§n tá»•ng há»£p nhiá»u section
    # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•

    # --- Diabetes (5 single-topic + 1 cross) ---
    {
        'id': 1, 'type': 'thematic', 'topics': ['diabetes'],
        'question': 'What are the comprehensive management strategies for type 2 diabetes mellitus, including pharmacological and non-pharmacological approaches?',
        'reference_answer': 'Management includes lifestyle modifications (diet, physical activity, weight loss), first-line metformin therapy, and escalation to SGLT2 inhibitors or GLP-1 receptor agonists for patients with cardiovascular disease or high risk. Insulin therapy is used when glycemic targets are not met. Regular monitoring of HbA1c, blood pressure, lipids, and renal function is essential.'
    },
    {
        'id': 2, 'type': 'thematic', 'topics': ['diabetes'],
        'question': 'How should clinicians screen for and manage diabetic microvascular complications including nephropathy, retinopathy, and peripheral neuropathy?',
        'reference_answer': 'Annual screening includes urine albumin-to-creatinine ratio and eGFR for nephropathy, dilated fundus exam for retinopathy, and comprehensive foot exam for neuropathy. Management includes optimizing glycemic control, blood pressure below 130/80 mmHg with ACE inhibitor or ARB for nephropathy, laser photocoagulation or anti-VEGF for proliferative retinopathy, and symptomatic medications for neuropathic pain.'
    },
    {
        'id': 3, 'type': 'thematic', 'topics': ['diabetes'],
        'question': 'What monitoring protocols and therapeutic interventions are recommended to preserve kidney function in patients with diabetic nephropathy?',
        'reference_answer': 'Screen annually with urine albumin-to-creatinine ratio and eGFR. Persistent UACR above 30 mg/g over three months confirms nephropathy. Treat with ACE inhibitor or ARB targeting blood pressure below 130/80 mmHg. Add SGLT2 inhibitor when eGFR is at least 20 and UACR exceeds 200. Avoid nephrotoxic agents and monitor potassium and creatinine after RAAS initiation.'
    },
    {
        'id': 4, 'type': 'thematic', 'topics': ['diabetes'],
        'question': 'How should diabetes management be individualized for elderly patients compared to younger adults?',
        'reference_answer': 'Elderly patients may have relaxed glycemic targets of 7.5 to 8 percent or higher depending on functional status, comorbidities, and life expectancy. Hypoglycemia-causing agents require caution. Simplified regimens are preferred for cognitive impairment. Regular assessment of functional status, fall risk, polypharmacy, and patient preferences guides individualization.'
    },
    {
        'id': 5, 'type': 'thematic', 'topics': ['diabetes'],
        'question': 'Beyond lowering blood sugar, what cardiovascular and renal benefits do GLP-1 receptor agonists and SGLT2 inhibitors provide in high-risk patients?',
        'reference_answer': 'SGLT2 inhibitors reduce hospitalizations for heart failure, slow CKD progression, and reduce cardiovascular mortality in patients with established CVD. GLP-1 receptor agonists reduce major adverse cardiovascular events, promote weight loss, and have renal protective effects. Both classes are preferred over other agents in patients with established CVD, heart failure, or CKD, independent of glycemic control needs.'
    },
    {
        'id': 6, 'type': 'thematic', 'topics': ['diabetes', 'hypertension', 'ckd'],
        'question': 'How should a patient with type 2 diabetes, hypertension, and early chronic kidney disease be managed comprehensively?',
        'reference_answer': 'Management requires ACE inhibitor or ARB as first-line antihypertensive for renoprotection, target blood pressure below 130/80 mmHg, SGLT2 inhibitor for cardio-renal protection, statin therapy, HbA1c target individualized based on CKD stage, avoidance of nephrotoxins, annual monitoring of eGFR and UACR, and dietary protein and sodium restriction.'
    },

    # --- Hypertension (4 single-topic + 1 cross) ---
    {
        'id': 7, 'type': 'thematic', 'topics': ['hypertension'],
        'question': 'What is the evidence-based treatment algorithm for hypertension including when to initiate therapy and medication selection?',
        'reference_answer': 'Initiate therapy at BP above 130/80 mmHg in high cardiovascular risk patients, or above 140/90 mmHg for lower risk. First-line agents include thiazide diuretics, ACE inhibitors, ARBs, and calcium channel blockers. Combination therapy is usually needed for Stage 2 hypertension. Selection is guided by comorbidities: ACE or ARB for diabetes or CKD, beta-blockers for heart failure or post-MI, aldosterone antagonists for resistant hypertension.'
    },
    {
        'id': 8, 'type': 'thematic', 'topics': ['hypertension'],
        'question': 'What lifestyle modifications are recommended for hypertension management and what is the expected magnitude of blood pressure reduction for each?',
        'reference_answer': 'DASH diet reduces BP by 8 to 14 mmHg; sodium restriction to below 2.4g per day reduces BP by 2 to 8 mmHg; weight loss of 10 kg reduces BP by 5 to 20 mmHg; regular aerobic exercise reduces BP by 4 to 9 mmHg; limiting alcohol reduces BP by 2 to 4 mmHg. Combination of lifestyle changes can achieve reductions comparable to single drug therapy.'
    },
    {
        'id': 9, 'type': 'thematic', 'topics': ['hypertension'],
        'question': 'How should resistant hypertension be defined and managed according to VA/DoD guidelines?',
        'reference_answer': 'Resistant hypertension is BP above target despite optimal doses of three antihypertensives including a diuretic. Management includes confirming medication adherence, ruling out secondary causes such as renal artery stenosis, primary aldosteronism, and sleep apnea, optimizing diuretic therapy, adding aldosterone antagonist as fourth agent, and considering specialist referral.'
    },
    {
        'id': 10, 'type': 'thematic', 'topics': ['hypertension', 'diabetes'],
        'question': 'What are the specific blood pressure treatment goals and preferred medications for patients with hypertension and diabetes mellitus?',
        'reference_answer': 'Target blood pressure is below 130/80 mmHg for patients with diabetes. ACE inhibitors or ARBs are preferred first-line agents due to renoprotective and cardioprotective benefits. Thiazide diuretics and calcium channel blockers are effective second-line agents. Avoid combining ACE inhibitor with ARB. Regular monitoring of renal function and electrolytes is required.'
    },
    {
        'id': 11, 'type': 'thematic', 'topics': ['hypertension', 'copd'],
        'question': 'What are the considerations for antihypertensive therapy selection in patients with coexisting COPD?',
        'reference_answer': 'Cardioselective beta-blockers can be used cautiously as they have minimal bronchoconstriction risk. Non-selective beta-blockers should be avoided. ACE inhibitors may worsen cough in COPD patients. Calcium channel blockers and thiazide diuretics are safe first-line alternatives. Monitor for drug interactions with bronchodilators causing tachycardia.'
    },

    # --- COPD (4 single-topic + 1 cross) ---
    {
        'id': 12, 'type': 'thematic', 'topics': ['copd'],
        'question': 'How should COPD severity be classified and how does classification guide treatment selection?',
        'reference_answer': 'COPD severity uses GOLD classification based on post-bronchodilator FEV1 percentage predicted and symptom or exacerbation burden. GOLD A: low symptoms, low risk â€” short-acting bronchodilator as needed. GOLD B: more symptoms, low risk â€” long-acting bronchodilator. GOLD C: few symptoms, high risk â€” LAMA. GOLD D: more symptoms, high risk â€” LABA plus LAMA, add ICS for frequent exacerbations.'
    },
    {
        'id': 13, 'type': 'thematic', 'topics': ['copd'],
        'question': 'What are the recommended strategies for prevention and management of COPD exacerbations?',
        'reference_answer': 'Prevention includes smoking cessation, annual influenza and pneumococcal vaccination, and optimized maintenance therapy with LABA or LAMA. Mild exacerbations are managed with increased bronchodilators. Moderate to severe exacerbations require systemic corticosteroids for five days, antibiotics for purulent sputum, and supplemental oxygen. Hospitalization is indicated for severe dyspnea or respiratory failure.'
    },
    {
        'id': 14, 'type': 'thematic', 'topics': ['copd'],
        'question': 'What is the evidence base for pulmonary rehabilitation in COPD and what components does it include?',
        'reference_answer': 'Pulmonary rehabilitation improves exercise tolerance, dyspnea, health-related quality of life, and reduces hospitalizations. It is indicated for symptomatic patients with FEV1 below 50 percent or those with significant functional limitation despite pharmacotherapy. Components include supervised aerobic and resistance exercise, patient education, nutritional support, and psychosocial support. Maintenance programs help sustain benefits.'
    },
    {
        'id': 15, 'type': 'thematic', 'topics': ['copd'],
        'question': 'When is long-term oxygen therapy indicated in COPD and what are the clinical goals?',
        'reference_answer': 'Long-term oxygen therapy is indicated for resting PaO2 at or below 55 mmHg or SpO2 at or below 88 percent, or PaO2 56 to 59 mmHg with cor pulmonale, polycythemia, or pulmonary hypertension. Goal is to maintain SpO2 at or above 90 percent. Use for at least 15 hours per day improves survival. Ambulatory oxygen is prescribed for exercise-induced desaturation.'
    },
    {
        'id': 16, 'type': 'thematic', 'topics': ['copd', 'diabetes'],
        'question': 'How should systemic corticosteroid therapy for COPD exacerbations be managed in patients with diabetes mellitus?',
        'reference_answer': 'Systemic corticosteroids cause hyperglycemia, requiring more frequent blood glucose monitoring. Insulin therapy may need to be initiated or intensified. A short course of five days of prednisone is preferred to minimize glycemic impact. SGLT2 inhibitors and metformin should be used cautiously during acute illness. Glucose targets may be relaxed to 140 to 180 mg/dL during hospitalization.'
    },

    # --- CKD (4 single-topic + 1 cross) ---
    {
        'id': 17, 'type': 'thematic', 'topics': ['ckd'],
        'question': 'How should chronic kidney disease be classified and what does staging guide in terms of monitoring and management?',
        'reference_answer': 'CKD is classified by GFR category G1 through G5 and albuminuria category A1 through A3. Higher stages indicate higher risk of progression and complications. G1 to G2 requires risk factor management and annual monitoring. G3a to G3b requires more frequent monitoring, anemia management, and mineral bone disease screening. G4 to G5 requires nephrology referral and preparation for renal replacement therapy.'
    },
    {
        'id': 18, 'type': 'thematic', 'topics': ['ckd', 'diabetes', 'hypertension'],
        'question': 'Which drug classes have demonstrated the strongest evidence for slowing kidney disease progression in diabetic nephropathy?',
        'reference_answer': 'ACE inhibitors or ARBs reduce proteinuria and slow progression, with target BP below 130/80 mmHg. SGLT2 inhibitors significantly reduce CKD progression and cardiovascular events in patients with diabetic kidney disease. Finerenone reduces CKD progression and cardiovascular events as add-on therapy. Tight glycemic control with HbA1c between 7 and 8 percent slows nephropathy progression.'
    },
    {
        'id': 19, 'type': 'thematic', 'topics': ['ckd'],
        'question': 'What are the nutritional recommendations for patients with chronic kidney disease not on dialysis?',
        'reference_answer': 'Dietary protein restriction to 0.6 to 0.8 g per kg per day may slow CKD progression. Sodium restriction to below 2.3g per day helps blood pressure control. Potassium restriction is needed for patients with hyperkalemia when GFR is below 30. Phosphorus restriction is recommended for those with hyperphosphatemia. Adequate caloric intake of 25 to 35 kcal per kg per day prevents malnutrition.'
    },
    {
        'id': 20, 'type': 'thematic', 'topics': ['ckd'],
        'question': 'What are the mineral and bone disorder complications of CKD and how are they managed?',
        'reference_answer': 'CKD-MBD includes hyperphosphatemia, hypocalcemia, secondary hyperparathyroidism, and renal osteodystrophy. Management includes dietary phosphorus restriction, phosphate binders, active vitamin D analogs for elevated PTH, and cinacalcet for refractory hyperparathyroidism. PTH targets are 2 to 9 times upper normal limit based on CKD stage. Monitor calcium, phosphorus, and PTH every 3 to 12 months.'
    },
    {
        'id': 21, 'type': 'thematic', 'topics': ['ckd', 'hypertension'],
        'question': 'What are the blood pressure targets and preferred antihypertensive agents for patients with CKD?',
        'reference_answer': 'Target BP is below 130/80 mmHg for most CKD patients. ACE inhibitors or ARBs are preferred for patients with proteinuria above 300 mg/g due to renoprotective effect. Monitor potassium and creatinine within 1 to 2 weeks of initiation. Avoid combining ACE inhibitor with ARB due to hyperkalemia and acute kidney injury risk. Diuretics are useful for volume management in CKD.'
    },

    # --- Dyslipidemia (4 single-topic + 1 cross) ---
    {
        'id': 22, 'type': 'thematic', 'topics': ['dyslipidemia'],
        'question': 'What is the evidence-based approach to statin therapy for cardiovascular risk reduction including indication, intensity, and monitoring?',
        'reference_answer': 'High-intensity statins are recommended for established ASCVD, LDL at or above 190 mg/dL, or diabetes age 40 to 75 with 10-year risk at or above 7.5 percent. Moderate-intensity statins for primary prevention with 10-year ASCVD risk at or above 10 percent. Obtain baseline lipid panel, then recheck 4 to 12 weeks after initiation, then annually. Monitor for myopathy with CK if symptoms occur.'
    },
    {
        'id': 23, 'type': 'thematic', 'topics': ['dyslipidemia', 'diabetes'],
        'question': 'How should lipid-lowering therapy be tailored for patients with type 2 diabetes mellitus who are at elevated cardiovascular risk?',
        'reference_answer': 'Statin therapy is recommended for all diabetic patients aged 40 to 75, regardless of baseline LDL. High-intensity statin for those with established CVD or multiple risk factors. LDL goal below 70 mg/dL for high-risk patients. Add ezetimibe if LDL remains elevated on maximum tolerated statin. PCSK9 inhibitors for very high-risk patients not meeting LDL targets. Fibrates for severe hypertriglyceridemia above 500 mg/dL.'
    },
    {
        'id': 24, 'type': 'thematic', 'topics': ['dyslipidemia'],
        'question': 'What non-statin therapies are available for patients who cannot tolerate statins or who need additional LDL reduction?',
        'reference_answer': 'Ezetimibe reduces LDL by 15 to 25 percent and is first add-on to statin. PCSK9 inhibitors reduce LDL by 50 to 60 percent and reduce cardiovascular events in high-risk patients. Bile acid sequestrants reduce LDL by 15 to 30 percent but worsen triglycerides. Bempedoic acid is an option for statin-intolerant patients. Fibrates and omega-3 are used for hypertriglyceridemia.'
    },
    {
        'id': 25, 'type': 'thematic', 'topics': ['dyslipidemia', 'ckd'],
        'question': 'In patients with CKD who remain above their LDL goal despite statin therapy, what additional lipid-lowering options are recommended?',
        'reference_answer': 'Ezetimibe added to maximally tolerated statin reduces LDL by an additional 15 to 25 percent and reduces cardiovascular events. PCSK9 inhibitors are indicated for very high-risk patients with LDL above goal on maximum statin plus ezetimibe. Inclisiran is a twice-yearly siRNA alternative. All are indicated for established ASCVD with LDL above 70 mg/dL despite maximally tolerated statin.'
    },
    {
        'id': 26, 'type': 'thematic', 'topics': ['dyslipidemia'],
        'question': 'How should cardiovascular risk be calculated and used to guide dyslipidemia treatment decisions?',
        'reference_answer': 'The Pooled Cohort Equation estimates 10-year ASCVD risk using age, sex, race, total cholesterol, HDL, systolic BP, treatment status, diabetes, and smoking. Risk categories: low below 5 percent, borderline 5 to 7.4 percent, intermediate 7.5 to 19.9 percent, high 20 percent or above. Statin therapy is recommended for intermediate and high-risk patients. Risk enhancers such as high Lp(a) or coronary calcium score can guide decisions in borderline-risk patients.'
    },

    # --- Obesity (4 single-topic + 1 cross) ---
    {
        'id': 27, 'type': 'thematic', 'topics': ['obesity'],
        'question': 'What is the comprehensive approach to obesity management including behavioral, pharmacological, and surgical interventions?',
        'reference_answer': 'First-line treatment is intensive behavioral intervention combining reduced-calorie diet, increased physical activity, and behavioral strategies targeting at least 5 percent weight loss. Pharmacotherapy is adjunct for BMI at or above 30 or at or above 27 with comorbidities. Bariatric surgery for BMI at or above 40 or at or above 35 with comorbidities provides greatest long-term weight loss and metabolic benefits.'
    },
    {
        'id': 28, 'type': 'thematic', 'topics': ['obesity', 'diabetes'],
        'question': 'How does intentional weight reduction improve cardiometabolic outcomes in patients with obesity and comorbid diabetes or hypertension?',
        'reference_answer': 'Weight loss of 5 to 10 percent improves glycemic control and often allows reduction in diabetes medications. Blood pressure decreases approximately 1 mmHg per kg weight lost. Bariatric surgery can induce diabetes remission in up to 60 to 80 percent of patients. Weight loss also reduces cardiovascular risk, sleep apnea severity, and joint pain. Medication adjustment is needed to prevent hypoglycemia or hypotension as weight is lost.'
    },
    {
        'id': 29, 'type': 'thematic', 'topics': ['obesity'],
        'question': 'What are the indications, contraindications, and expected outcomes of bariatric surgery for obesity management?',
        'reference_answer': 'Indications include BMI at or above 40 kg/m2, or BMI at or above 35 with obesity-related comorbidities such as type 2 diabetes, hypertension, or sleep apnea. Contraindications include active substance use disorder, uncontrolled psychiatric illness, or inability to comply with follow-up. Roux-en-Y gastric bypass produces 60 to 80 percent excess weight loss. Both procedures reduce risk of type 2 diabetes, hypertension, and cardiovascular disease.'
    },
    {
        'id': 30, 'type': 'thematic', 'topics': ['obesity', 'ckd'],
        'question': 'What response criteria and safety monitoring are required during pharmacotherapy for obesity?',
        'reference_answer': 'Evaluate response at 12 weeks â€” discontinue if less than 5 percent weight loss is achieved. Target 5 to 10 percent total body weight loss as clinically significant. Monitor blood pressure, heart rate, and mood during treatment. GLP-1 agonists require monitoring for gastrointestinal side effects and pancreatitis. Phentermine-topiramate requires monthly pregnancy testing. Naltrexone-bupropion is contraindicated with uncontrolled hypertension.'
    },

    # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
    # FACTOID QUESTIONS (30) â€” tráº£ lá»i trong 1 chunk
    # PhÃ¢n phá»‘i: 5 má»—i topic (diabetes/HTN/COPD/CKD/dyslipidemia/obesity)
    # Bao gá»“m cross-topic factoid vÃ  paraphrase Ä‘á»ƒ trÃ¡nh BM25 bias
    # â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•

    # --- Diabetes factoid (5) ---
    {
        'id': 31, 'type': 'factoid', 'topics': ['diabetes'],
        'question': 'What is the glycemic control goal expressed as HbA1c for a typical non-pregnant adult with type 2 diabetes?',
        'reference_answer': 'The recommended HbA1c goal is below 7 percent (53 mmol/mol) for most non-pregnant adults with type 2 diabetes.'
    },
    {
        'id': 32, 'type': 'factoid', 'topics': ['diabetes'],
        'question': 'How frequently should HbA1c be checked in a patient with well-controlled type 2 diabetes?',
        'reference_answer': 'HbA1c should be measured twice yearly, every 6 months, in patients who are meeting treatment goals and have stable glycemic control.'
    },
    {
        'id': 33, 'type': 'factoid', 'topics': ['diabetes'],
        'question': 'Which oral agent is recommended as the initial drug of choice for type 2 diabetes in the absence of contraindications?',
        'reference_answer': 'Metformin is the recommended first-line pharmacological agent for type 2 diabetes when not contraindicated, due to its efficacy, safety, cardiovascular neutrality, and low cost.'
    },
    {
        'id': 34, 'type': 'factoid', 'topics': ['diabetes', 'ckd'],
        'question': 'Below what kidney function threshold should SGLT2 inhibitors not be started for glycemic benefit?',
        'reference_answer': 'SGLT2 inhibitors should not be initiated for glycemic benefit when eGFR falls below 20 mL/min/1.73m2, as glycemic efficacy is significantly reduced at that level.'
    },
    {
        'id': 35, 'type': 'factoid', 'topics': ['diabetes'],
        'question': 'What relaxed HbA1c range is acceptable for an older patient with multiple comorbidities and limited life expectancy?',
        'reference_answer': 'A relaxed HbA1c target of 7.5 to 8 percent or higher may be appropriate for elderly patients with significant comorbidities, functional impairment, or limited life expectancy.'
    },

    # --- Hypertension factoid (5) ---
    {
        'id': 36, 'type': 'factoid', 'topics': ['hypertension'],
        'question': 'At what blood pressure reading is a diagnosis of hypertension established per VA/DoD guidelines?',
        'reference_answer': 'Hypertension is diagnosed when systolic BP is at or above 130 mmHg or diastolic BP is at or above 80 mmHg, based on the average of properly measured readings on two or more occasions.'
    },
    {
        'id': 37, 'type': 'factoid', 'topics': ['hypertension'],
        'question': 'Before starting antihypertensive medication for Stage 1 hypertension, what non-drug approaches should be trialed and for how long?',
        'reference_answer': 'Lifestyle modifications including DASH diet, sodium restriction, weight loss, aerobic exercise, and alcohol limitation should be trialed for 3 to 6 months before initiating pharmacotherapy in Stage 1 hypertension without high cardiovascular risk.'
    },
    {
        'id': 38, 'type': 'factoid', 'topics': ['hypertension'],
        'question': 'What is the recommended systolic and diastolic BP goal for most patients receiving antihypertensive treatment?',
        'reference_answer': 'The recommended blood pressure goal is below 130/80 mmHg for most patients with hypertension, consistent with reduction in cardiovascular events.'
    },
    {
        'id': 39, 'type': 'factoid', 'topics': ['hypertension'],
        'question': 'How many medications at optimal doses, including which drug class, must fail before hypertension is classified as treatment-resistant?',
        'reference_answer': 'Hypertension is classified as resistant when BP remains above target despite three or more antihypertensive medications at optimal doses, ideally including a diuretic.'
    },
    {
        'id': 40, 'type': 'factoid', 'topics': ['hypertension', 'ckd'],
        'question': 'Which antihypertensive drug class is preferred for a patient with both high blood pressure and significant proteinuria?',
        'reference_answer': 'ACE inhibitors or ARBs are the preferred antihypertensive agents for patients with CKD and significant proteinuria due to their renoprotective effect in reducing albuminuria and slowing kidney disease progression.'
    },

    # --- COPD factoid (5) ---
    {
        'id': 41, 'type': 'factoid', 'topics': ['copd'],
        'question': 'What spirometry ratio value confirms airflow obstruction consistent with COPD after bronchodilator administration?',
        'reference_answer': 'COPD is confirmed by a post-bronchodilator FEV1/FVC ratio below 0.70, indicating persistent airflow obstruction.'
    },
    {
        'id': 42, 'type': 'factoid', 'topics': ['copd'],
        'question': 'How many days of oral prednisone at 40 mg is recommended to treat a moderate COPD exacerbation?',
        'reference_answer': 'A 5-day course of prednisone 40 mg daily is the recommended duration for systemic corticosteroid therapy in a COPD exacerbation, as it is as effective as longer courses with fewer side effects.'
    },
    {
        'id': 43, 'type': 'factoid', 'topics': ['copd'],
        'question': 'What resting oxygen saturation level on room air meets the threshold for prescribing home oxygen in COPD?',
        'reference_answer': 'Long-term oxygen therapy is indicated for COPD patients with resting oxygen saturation at or below 88 percent (SpO2 â‰¤88%) or PaO2 at or below 55 mmHg on room air.'
    },
    {
        'id': 44, 'type': 'factoid', 'topics': ['copd'],
        'question': 'What is the minimum daily duration of oxygen use required to achieve a survival benefit in hypoxemic COPD patients?',
        'reference_answer': 'Long-term oxygen therapy must be used for at least 15 hours per day to improve survival in patients with COPD and chronic hypoxemia.'
    },
    {
        'id': 45, 'type': 'factoid', 'topics': ['copd', 'diabetes'],
        'question': 'What glucose range is acceptable during hospitalization for a diabetic patient receiving corticosteroids for a COPD flare?',
        'reference_answer': 'During hospitalization for a COPD exacerbation requiring corticosteroids, a blood glucose target of 140 to 180 mg/dL is acceptable for patients with diabetes to balance glycemic control with hypoglycemia risk.'
    },

    # --- CKD factoid (5) ---
    {
        'id': 46, 'type': 'factoid', 'topics': ['ckd'],
        'question': 'What eGFR range defines CKD Stage G3a indicating mildly to moderately decreased kidney function?',
        'reference_answer': 'CKD Stage G3a is defined by an eGFR of 45 to 59 mL/min/1.73m2, indicating mildly to moderately decreased kidney function.'
    },
    {
        'id': 47, 'type': 'factoid', 'topics': ['ckd'],
        'question': 'What urine albumin-to-creatinine ratio values define moderately and severely increased albuminuria in CKD classification?',
        'reference_answer': 'Moderately increased albuminuria (Category A2) is defined by UACR of 30 to 300 mg/g, and severely increased albuminuria (A3) is defined as greater than 300 mg/g.'
    },
    {
        'id': 48, 'type': 'factoid', 'topics': ['ckd'],
        'question': 'At what stage of kidney decline should a patient be sent to nephrology to discuss future renal replacement options?',
        'reference_answer': 'Nephrology referral is recommended when eGFR falls below 30 mL/min/1.73m2 (Stage G4) for evaluation of renal replacement therapy options and management of advanced CKD complications.'
    },
    {
        'id': 49, 'type': 'factoid', 'topics': ['ckd'],
        'question': 'Below what hemoglobin level should erythropoiesis-stimulating agent therapy be considered in a CKD patient?',
        'reference_answer': 'Erythropoiesis-stimulating agents are considered when hemoglobin falls below 10 g/dL in CKD patients after iron deficiency has been corrected.'
    },
    {
        'id': 50, 'type': 'factoid', 'topics': ['ckd', 'diabetes'],
        'question': 'What daily protein intake is recommended to slow disease progression in a non-dialysis CKD patient?',
        'reference_answer': 'Dietary protein restriction to 0.6 to 0.8 g per kg per day is recommended for non-dialysis CKD patients as it may slow kidney disease progression.'
    },

    # --- Dyslipidemia factoid (5) ---
    {
        'id': 51, 'type': 'factoid', 'topics': ['dyslipidemia'],
        'question': 'What is the lipid-lowering goal for a patient with a prior heart attack or stroke receiving statin therapy?',
        'reference_answer': 'For patients with established ASCVD (very high risk), the recommended LDL cholesterol goal is below 70 mg/dL, with high-intensity statin therapy as the primary intervention.'
    },
    {
        'id': 52, 'type': 'factoid', 'topics': ['dyslipidemia'],
        'question': 'Above what serum triglyceride concentration is drug therapy needed to prevent acute pancreatitis?',
        'reference_answer': 'Pharmacological treatment with fibrates or omega-3 fatty acids is indicated when triglyceride levels exceed 500 mg/dL to reduce the risk of acute pancreatitis.'
    },
    {
        'id': 53, 'type': 'factoid', 'topics': ['dyslipidemia'],
        'question': 'What additional percentage reduction in LDL can be expected when ezetimibe is added to a statin regimen?',
        'reference_answer': 'Adding ezetimibe to a statin reduces LDL cholesterol by an additional 15 to 25 percent beyond what the statin alone achieves.'
    },
    {
        'id': 54, 'type': 'factoid', 'topics': ['dyslipidemia', 'diabetes'],
        'question': 'Starting at what age should statin therapy be considered for all patients with type 2 diabetes regardless of their LDL level?',
        'reference_answer': 'Statin therapy is recommended for all patients with type 2 diabetes aged 40 to 75 years, regardless of their baseline LDL cholesterol level.'
    },
    {
        'id': 55, 'type': 'factoid', 'topics': ['dyslipidemia'],
        'question': 'What 10-year cardiovascular risk threshold calculated by the Pooled Cohort Equation warrants initiating statin therapy for primary prevention?',
        'reference_answer': 'A 10-year ASCVD risk of 7.5 percent or higher calculated using the Pooled Cohort Equation is the threshold at which moderate to high-intensity statin therapy is recommended for primary prevention.'
    },

    # --- Obesity factoid (5) ---
    {
        'id': 56, 'type': 'factoid', 'topics': ['obesity'],
        'question': 'What minimum body weight reduction is considered clinically meaningful for improving obesity-related comorbidities?',
        'reference_answer': 'A weight loss of 5 percent or more of initial body weight is considered clinically significant and is associated with meaningful improvements in blood pressure, glycemic control, and lipid levels.'
    },
    {
        'id': 57, 'type': 'factoid', 'topics': ['obesity'],
        'question': 'What BMI cutoff qualifies a patient without comorbidities for bariatric surgical intervention?',
        'reference_answer': 'Bariatric surgery is indicated for patients with a BMI of 40 kg/m2 or greater without obesity-related comorbidities, or BMI of 35 kg/m2 or greater with significant comorbidities such as type 2 diabetes or hypertension.'
    },
    {
        'id': 58, 'type': 'factoid', 'topics': ['obesity'],
        'question': 'At what point during pharmacotherapy for obesity should the medication be stopped if weight loss response is inadequate?',
        'reference_answer': 'Anti-obesity medication should be discontinued if less than 5 percent weight loss is achieved after 12 weeks of treatment at the therapeutic dose.'
    },
    {
        'id': 59, 'type': 'factoid', 'topics': ['obesity', 'hypertension'],
        'question': 'Which weight-loss medication is contraindicated in patients with uncontrolled high blood pressure?',
        'reference_answer': 'Naltrexone-bupropion is contraindicated in patients with uncontrolled hypertension due to its sympathomimetic effects that can further elevate blood pressure.'
    },
    {
        'id': 60, 'type': 'factoid', 'topics': ['obesity', 'diabetes'],
        'question': 'What proportion of obese patients with type 2 diabetes may experience diabetes remission following bariatric surgery?',
        'reference_answer': 'Bariatric surgery can induce diabetes remission in up to 60 to 80 percent of obese patients with type 2 diabetes, making it one of the most effective interventions for long-term glycemic control.'
    },
]

QA_BENCHMARK_FINAL = QA_BENCHMARK_V2

def get_qa_benchmark():
    return list(QA_BENCHMARK_V2)

__all__ = ["QA_BENCHMARK_V2", "QA_BENCHMARK_FINAL", "get_qa_benchmark"]
