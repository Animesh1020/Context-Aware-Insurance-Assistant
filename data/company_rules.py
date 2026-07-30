company_rules = {
    "general_rules": [
        "All policyholders must complete KYC verification before policy activation.",
        "Policy documents must be submitted within 30 days of purchase.",
        "Providing false information may result in policy cancellation.",
        "Claims are processed only for active policies.",
        "The company reserves the right to investigate suspicious claims."
    ],

    "health_insurance": {
        "waiting_period": "30 Days",
        "pre_existing_disease_waiting_period": "36 Months",
        "cashless_hospitalization": True,
        "network_hospitals": 12000,
        "room_rent_limit": "Single Private Room",
        "icu_limit": "Covered up to Sum Insured",
        "ambulance_cover": "Up to ₹5,000 per hospitalization",
        "annual_health_checkup": True,
        "maternity_cover": "Available with Add-on",
        "organ_donor_cover": True,
        "day_care_procedures": "Covered",
        "pre_hospitalization": "30 Days",
        "post_hospitalization": "60 Days",
        "claim_submission_days": 30
    },

    "motor_insurance": {
        "third_party_cover": True,
        "own_damage_cover": True,
        "zero_depreciation_addon": True,
        "roadside_assistance": True,
        "engine_protection": "Available as Add-on",
        "consumables_cover": True,
        "claim_intimation": "Within 48 Hours",
        "cashless_garages": 5500,
        "survey_required": True
    },

    "life_insurance": {
        "minimum_entry_age": 18,
        "maximum_entry_age": 65,
        "policy_term": "10 to 35 Years",
        "suicide_clause": "Not covered during first 12 months",
        "death_benefit": "100% Sum Assured",
        "accidental_death_rider": True,
        "critical_illness_rider": True,
        "nominee_required": True
    },

    "travel_insurance": {
        "medical_emergency": True,
        "trip_cancellation": True,
        "passport_loss": True,
        "baggage_delay": True,
        "flight_delay": True,
        "personal_liability": True,
        "adventure_sports": "Available with Add-on",
        "claim_intimation": "Within 7 Days"
    },

    "claim_processing": {
        "minimum_processing_time": "2 Days",
        "maximum_processing_time": "15 Days",
        "documents_required": [
            "Claim Form",
            "Policy Copy",
            "Identity Proof",
            "Medical Reports",
            "Original Bills",
            "Discharge Summary",
            "Cancelled Cheque"
        ],
        "claim_statuses": [
            "Pending",
            "Approved",
            "Rejected",
            "Under Review"
        ]
    },

    "premium_payment": {
        "payment_modes": [
            "UPI",
            "Credit Card",
            "Debit Card",
            "Net Banking",
            "Cheque",
            "NEFT"
        ],
        "grace_period": "30 Days",
        "late_payment_penalty": "Applicable after grace period",
        "auto_debit": True
    },

    "renewal_rules": {
        "renewal_notice": "Sent 30 Days before expiry",
        "renewal_window": "30 Days",
        "lapsed_policy_revival": "Allowed within 90 Days",
        "medical_checkup_required": "For selected policies"
    },

    "kyc_rules": {
        "mandatory_documents": [
            "Aadhaar Card",
            "PAN Card",
            "Passport Size Photograph",
            "Address Proof"
        ],
        "verification_required": True,
        "pending_kyc_action": "Account Suspension"
    },

    "fraud_detection": {
        "multiple_claims_check": True,
        "duplicate_document_check": True,
        "hospital_verification": True,
        "field_investigation": True,
        "blacklisted_hospitals_check": True,
        "fraud_action": "Immediate claim rejection and policy cancellation"
    },

    "customer_support": {
        "helpline_number": "1800-123-4567",
        "email": "support@insuranceai.com",
        "working_hours": "24x7",
        "claim_support": True,
        "policy_support": True,
        "renewal_support": True
    },

    "policy_cancellation": {
        "free_look_period": "15 Days",
        "refund_allowed": True,
        "processing_time": "7 Working Days",
        "required_documents": [
            "Cancellation Request",
            "Original Policy Document",
            "Identity Proof"
        ]
    },

    "exclusions": [
        "Self-inflicted injuries",
        "Cosmetic surgery",
        "Experimental treatment",
        "War and terrorism",
        "Illegal activities",
        "Substance abuse",
        "Fraudulent claims",
        "Treatment outside policy coverage",
        "Pre-existing diseases during waiting period"
    ]
}