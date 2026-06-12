from pathlib import Path

docs_dir = Path(__file__).resolve().parent / "data" / "documents"

general_docs = {
    "hospital_hr_handbook.md": """# Hospital HR Handbook

## Leave Policy

All employees are entitled to 20 days of paid leave per year. Sick leave requires a medical certificate for absences exceeding 3 consecutive days. Maternity leave is 26 weeks as per Indian law. Paternity leave is 15 days.

## Code of Conduct

All staff must maintain professional decorum at all times. Patient confidentiality is paramount. Any breach of patient data will result in immediate disciplinary action. Mobile phones must be on silent mode in clinical areas.

## General FAQs

Q: How do I update my emergency contact?
A: Visit the HR office with a valid ID proof. Changes are updated within 24 hours.

Q: What are the working hours?
A: Standard shift is 8 hours. Doctors may have extended shifts during on-call duties.
""",
    "staff_leave_policy.md": """# Staff Leave Policy

## Annual Leave
- 20 days per calendar year
- Must be applied 7 days in advance
- Manager approval required

## Sick Leave
- 12 days per year
- Medical certificate required for 3+ consecutive days
- Unused sick leave does not carry forward

## Emergency Leave
- 5 days per year for family emergencies
- Intimation within 24 hours required
- Supporting documents to be submitted within 7 days

## Compensatory Off
- Granted for working on holidays
- Must be availed within 30 days of the holiday worked
""",
}

clinical_docs = {
    "treatment_protocols.md": """# Clinical Treatment Protocols

## Hypertension Management

### First-Line Treatment
- ACE inhibitors: Lisinopril 10-20mg once daily
- ARBs: Losartan 50-100mg once daily
- Calcium channel blockers: Amlodipine 5-10mg once daily
- Thiazide diuretics: Hydrochlorothiazide 12.5-25mg once daily

### Target Blood Pressure
- General population: <140/90 mmHg
- Diabetic patients: <130/80 mmHg
- Elderly (>65 years): <150/90 mmHg

## Diabetes Management

### Type 2 Diabetes - Stepwise Approach
1. Metformin 500mg twice daily (titrate to 1000mg BD)
2. Add Sulfonylurea: Glimepiride 1-2mg once daily
3. Add SGLT2 inhibitor: Empagliflozin 10mg once daily
4. Insulin therapy if HbA1c remains >7%

### HbA1c Targets
- Non-diabetic: <5.7%
- Diabetic (general): <7%
- Elderly diabetic: <8%

## Antibiotic Guidelines

### Community-Acquired Pneumonia
- Amoxicillin 500mg TID for 5-7 days
- If severe: Ceftriaxone 1g IV + Azithromycin 500mg IV
- Duration: 7-10 days

### Urinary Tract Infection
- Uncomplicated: Nitrofurantoin 100mg BID for 5 days
- Complicated: Ciprofloxacin 500mg BID for 7 days
""",
    "drug_formulary.md": """# Standard Drug Formulary

## Cardiovascular Drugs

### Anti-Hypertensives
| Drug Name | Generic Name | Dosage Form | Strength | Price (INR) |
|-----------|--------------|-------------|----------|-------------|
| Amlodac | Amlodipine | Tablet | 5mg, 10mg | 45, 85 |
| Losartan | Losartan | Tablet | 25mg, 50mg, 100mg | 35, 65, 120 |
| Metoprolol | Metoprolol | Tablet | 25mg, 50mg, 100mg | 25, 40, 70 |

### Anti-Diabetics
| Drug Name | Generic Name | Dosage Form | Strength | Price (INR) |
|-----------|--------------|-------------|----------|-------------|
| Glucophage | Metformin | Tablet | 500mg, 850mg, 1000mg | 30, 55, 80 |
| Glycomet | Metformin | Tablet | 500mg | 28 |
| Januvia | Sitagliptin | Tablet | 25mg, 50mg, 100mg | 180, 350, 600 |

### Statins
| Drug Name | Generic Name | Dosage Form | Strength | Price (INR) |
|-----------|--------------|-------------|----------|-------------|
| Atorva | Atorvastatin | Tablet | 10mg, 20mg, 40mg | 55, 95, 150 |
| Rosuvast | Rosuvastatin | Tablet | 5mg, 10mg, 20mg | 60, 110, 180 |

## ICD-10 Codes Reference

### Common Diagnosis Codes
- I10: Essential (primary) hypertension
- E11.9: Type 2 diabetes mellitus without complications
- I25.10: Atherosclerotic heart disease
- J18.9: Pneumonia, unspecified organism
- N39.0: Urinary tract infection
""",
}

nursing_docs = {
    "icu_nursing_procedures.md": """# ICU Nursing Procedures

## IV Cannulation Procedure

### Equipment Required
- IV cannula (appropriate gauge)
- Antiseptic solution (chlorhexidine 2%)
- Sterile gauze and adhesive tape
- Normal saline flush

### Step-by-Step Procedure
1. Explain procedure to patient and obtain consent
2. Select appropriate vein (prefer distal veins)
3. Apply tourniquet 4-6 inches above insertion site
4. Clean area with antiseptic in circular motion
5. Insert cannula at 15-30 degree angle
6. Observe for flashbacks
7. Advance cannula fully
8. Remove needle and secure with tape
9. Flush with normal saline
10. Document procedure and patient response

### Cannula Sizes
- 24G: Pediatric patients, elderly with fragile veins
- 22G: Adult patients, standard IV therapy
- 20G: Adult patients, blood transfusion, rapid infusion
- 18G: Trauma, surgery, rapid volume replacement
- 16G: Major surgery, massive transfusion

## Ventilator Care

### Daily Ventilator Checks
- Verify tube position (21-23cm at lips for adults)
- Check cuff pressure (20-25 cmH2O)
- Suction as needed (every 2-4 hours or PRN)
- Monitor SpO2, EtCO2, and respiratory parameters
- Document ventilator settings every shift

## Infection Control

### Hand Hygiene Protocol
1. Wet hands with water
2. Apply soap and lather for 20 seconds
3. Scrub all surfaces including between fingers
4. Rinse thoroughly under running water
5. Dry with single-use towel
6. Use towel to turn off faucet

### PPE Usage
- Gloves: When in contact with blood/body fluids
- Gown: When clothing contamination is possible
- Mask: When airborne precautions needed
- Face shield: When splash risk exists
""",
    "infection_control.md": """# Infection Control Guidelines

## Standard Precautions

### When to Use
- All patient care activities
- Contact with blood, body fluids, non-intact skin
- Handling contaminated equipment or supplies

### Key Practices
1. Hand hygiene before and after patient contact
2. Use appropriate PPE based on anticipated exposure
3. Handle sharps safely - never recap needles
4. Properly dispose of contaminated waste
5. Clean and disinfect equipment between patients

## Transmission-Based Precautions

### Airborne Precautions (TB, COVID-19)
- Negative pressure room required
- N95 respirator for all staff entering room
- Limit patient transport
- Door must remain closed

### Droplet Precautions (Influenza, Meningitis)
- Patient in single room or cohort
- Surgical mask within 6 feet
- Maintain 3-foot distance from patient

### Contact Precautions (MRSA, C. difficile)
- gown and gloves for all room entry
- Dedicated patient equipment
- Private room preferred

## Surgical Site Infection Prevention

### Pre-Operative
- Antibiotic prophylaxis within 1 hour of incision
- Skin preparation with chlorhexidine-alcohol
- Maintain normothermia (>36°C)

### Post-Operative
- Early removal of drains when possible
- Sterile wound care
- Monitor for signs of infection daily
""",
}

billing_docs = {
    "insurance_billing_codes.md": """# Insurance Billing Code Reference

## Common CPT Codes

### Evaluation and Management
| CPT Code | Description | Fee (INR) |
|----------|-------------|-----------|
| 99201 | Office visit, new patient, straightforward | 1,500 |
| 99202 | Office visit, new patient, low complexity | 2,500 |
| 99203 | Office visit, new patient, moderate complexity | 3,500 |
| 99204 | Office visit, new patient, high complexity | 5,000 |
| 99211 | Office visit, established patient, minimal | 800 |
| 99212 | Office visit, established patient, straightforward | 1,200 |
| 99213 | Office visit, established patient, moderate | 2,000 |
| 99214 | Office visit, established patient, high | 3,500 |
| 99215 | Office visit, established patient, complex | 5,500 |

### Procedures
| CPT Code | Description | Fee (INR) |
|----------|-------------|-----------|
| 36415 | Venipuncture | 200 |
| 71046 | Chest X-ray, 2 views | 800 |
| 93000 | Electrocardiogram (ECG) | 500 |
| 93306 | Echocardiography, complete | 3,500 |
| 74177 | CT abdomen with contrast | 8,000 |
| 70553 | MRI brain with/without contrast | 12,000 |

## ICD-10 Billing Codes

### Cardiovascular
- I25.10 - Ischemic heart disease
- I48.91 - Atrial fibrillation
- I50.9 - Heart failure, unspecified

### Respiratory
- J44.1 - Chronic obstructive pulmonary disease
- J18.9 - Pneumonia

### Diabetes
- E11.9 - Type 2 diabetes mellitus without complications
- E11.65 - Type 2 diabetes with hyperglycemia

## Claim Submission Guidelines

### Required Documents
1. Patient identification and insurance card
2. Referral letter (if applicable)
3. Clinical notes and investigation reports
4. Original bills and receipts
5. Claim form (duly filled and signed)

### Filing Deadlines
- Cashless claims: Within 24 hours of admission
- Reimbursement claims: Within 30 days of discharge
- Emergency claims: Within 72 hours
""",
    "claim_submission_guide.md": """# Claim Submission Guide

## Step-by-Step Claim Process

### 1. Pre-Authorization (Cashless)
- Verify patient insurance eligibility
- Submit pre-auth form with clinical details
- Await insurance approval (typically 2-4 hours)
- Proceed with treatment upon approval

### 2. Claim Documentation
- Collect all original documents
- Complete claim form accurately
- Ensure all bills are itemized
- Attach diagnostic reports
- Include doctor's prescription

### 3. Claim Submission
- Submit to insurance helpdesk within 24 hours
- Obtain claim reference number
- Keep copies of all documents submitted
- Follow up weekly on claim status

### 4. Claim Status Tracking
- Pending: Under review
- Approved: Payment processing initiated
- Escalated: Needs additional documentation
- Denied: Reason documented, appeal possible

## Common Claim Denial Reasons

### Documentation Issues
- Missing or incomplete clinical notes
- Inconsistent patient information
- Expired insurance policy
- Non-disclosure of pre-existing conditions

### Coverage Issues
- Treatment not covered under policy
- Sub-limits exceeded
- Waiting period not completed
- Non-network hospital (for cashless)

### Appeal Process
1. Review denial reason carefully
2. Gather additional supporting documents
3. Write appeal letter with clinical justification
4. Submit within 30 days of denial
5. Follow up with insurance coordinator
""",
}

equipment_docs = {
    "equipment_operation_manual.md": """# Equipment Operation & Maintenance Manual

## CT Scanner - Siemens Somatom

### Daily Maintenance
1. Visual inspection of gantry and table
2. Check coolant levels
3. Verify emergency stop functionality
4. Clean patient table and headrest
5. Run self-diagnostic test

### Weekly Maintenance
1. Clean air filters
2. Check cable connections
3. Verify calibration with phantom
4. Test dose output
5. Review error logs

### Monthly Maintenance
1. Full calibration verification
2. Generator performance test
3. Cooling system inspection
4. Software updates check
5. Documentation review

## MRI Machine - GE Signa

### Safety Precautions
- MRI zone restrictions must be strictly followed
- No ferromagnetic materials in Zone 4
- All staff must be MRI-trained
- Emergency quench procedure posted
- Screening questionnaire mandatory for all patients

### Daily Checks
1. Helium level monitoring
2. Gradient coil function test
3. RF shielding inspection
4. Patient communication system test
5. Emergency response equipment check

## Ventilator - Hamilton C6

### Calibration Schedule
- Daily: O2 sensor calibration
- Weekly: Flow sensor calibration
- Monthly: Full system calibration
- Quarterly: Professional service visit

### Troubleshooting Guide
| Issue | Possible Cause | Solution |
|-------|---------------|----------|
| High pressure alarm | Kinked circuit | Check and straighten tubing |
| Low tidal volume | Leak in circuit | Replace circuit, check connections |
| O2 sensor fault | Aged sensor | Replace O2 cell |
| Apnea alarm | Patient disconnected | Reconnect and verify |
""",
    "calibration_guide.md": """# Equipment Calibration Guide

## General Calibration Principles

### Why Calibration Matters
- Ensures accurate measurements
- Maintains patient safety
- Meets regulatory requirements
- Reduces diagnostic errors
- Extends equipment lifespan

### Calibration Standards
- NABL accreditation requirements
- Manufacturer specifications
- Hospital quality committee guidelines
- National and international standards

## Specific Equipment Calibration

### Blood Gas Analyzer
- Frequency: Every 8 hours
- Calibration gases: Two-point (low and high)
- Acceptable range: ±2% of target values
- Documentation: Log every calibration result

### Infusion Pump
- Frequency: Before each patient use
- Flow rate accuracy: ±5% of set rate
- Alarm testing: Occlusion, air-in-line, completion
- Documentation: Patient chart and equipment log

### Defibrillator
- Frequency: Daily (automated) + monthly (manual)
- Energy output test: Verify at 50J, 100J, 200J, 360J
- ECG lead function: Verify all leads
- Battery capacity: Test after full charge

### Pulse Oximeter
- Frequency: Before each patient use
- SpO2 accuracy: ±2% (70-100% range)
- Pulse rate accuracy: ±3 bpm
- Probe functionality: Check all monitoring sites

## Calibration Documentation

### Required Records
1. Date and time of calibration
2. Equipment ID and serial number
3. Technician performing calibration
4. Calibration values (before and after)
5. Pass/fail status
6. Next calibration due date

### Out-of-Tolerance Protocol
1. Remove equipment from service immediately
2. Label as "OUT OF CALIBRATION - DO NOT USE"
3. Notify biomedical engineering
4. Schedule professional recalibration
5. Verify after recalibration
6. Document corrective action
""",
}


def create_docs():
    for collection_name, docs in [
        ("general", general_docs),
        ("clinical", clinical_docs),
        ("nursing", nursing_docs),
        ("billing", billing_docs),
        ("equipment", equipment_docs),
    ]:
        collection_dir = docs_dir / collection_name
        collection_dir.mkdir(parents=True, exist_ok=True)
        for filename, content in docs.items():
            filepath = collection_dir / filename
            filepath.write_text(content.strip(), encoding="utf-8")
            print(f"Created: {filepath}")


if __name__ == "__main__":
    create_docs()
    print("\nSample documents created successfully!")
