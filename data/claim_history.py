claim_history = [
    {
        "claim_id": "CL1001",
        "customer_id": "C101",
        "policy_id": "P1001",
        "claim_type": "Hospitalization",
        "claim_date": "2024-02-18",
        "hospital_or_garage": "Max Hospital, Delhi",
        "claimed_amount": "₹1,20,000",
        "approved_amount": "₹1,15,000",
        "claim_status": "Approved",
        "processing_time": "5 Days",
        "surveyor": "Rakesh Sharma",
        "documents_submitted": True,
        "remarks": "Approved after document verification."
    },

    {
        "claim_id": "CL1002",
        "customer_id": "C101",
        "policy_id": "P1001",
        "claim_type": "Day Care Procedure",
        "claim_date": "2024-05-10",
        "hospital_or_garage": "Fortis Hospital",
        "claimed_amount": "₹45,000",
        "approved_amount": "₹45,000",
        "claim_status": "Approved",
        "processing_time": "3 Days",
        "surveyor": "Amit Joshi",
        "documents_submitted": True,
        "remarks": "Cashless claim approved."
    },

    {
        "claim_id": "CL1003",
        "customer_id": "C102",
        "policy_id": "P1002",
        "claim_type": "Accidental Damage",
        "claim_date": "2024-04-12",
        "hospital_or_garage": "Maruti Authorized Garage",
        "claimed_amount": "₹80,000",
        "approved_amount": "₹75,000",
        "claim_status": "Approved",
        "processing_time": "6 Days",
        "surveyor": "Neeraj Singh",
        "documents_submitted": True,
        "remarks": "Depreciation deducted."
    },

    {
        "claim_id": "CL1004",
        "customer_id": "C102",
        "policy_id": "P1002",
        "claim_type": "Engine Damage",
        "claim_date": "2024-06-20",
        "hospital_or_garage": "Honda Service Center",
        "claimed_amount": "₹1,40,000",
        "approved_amount": "₹0",
        "claim_status": "Rejected",
        "processing_time": "4 Days",
        "surveyor": "Neeraj Singh",
        "documents_submitted": True,
        "remarks": "Damage due to water ingression. Policy exclusion."
    },

    {
        "claim_id": "CL1005",
        "customer_id": "C103",
        "policy_id": "P1003",
        "claim_type": "Hospitalization",
        "claim_date": "2024-03-05",
        "hospital_or_garage": "Manipal Hospital",
        "claimed_amount": "₹2,30,000",
        "approved_amount": "₹0",
        "claim_status": "Rejected",
        "processing_time": "7 Days",
        "surveyor": "Pooja Mehta",
        "documents_submitted": False,
        "remarks": "Policy suspended due to pending KYC."
    },

    {
        "claim_id": "CL1006",
        "customer_id": "C103",
        "policy_id": "P1003",
        "claim_type": "ICU Expenses",
        "claim_date": "2024-06-11",
        "hospital_or_garage": "Apollo Hospital",
        "claimed_amount": "₹3,00,000",
        "approved_amount": "₹0",
        "claim_status": "Pending",
        "processing_time": "In Progress",
        "surveyor": "Pooja Mehta",
        "documents_submitted": False,
        "remarks": "Awaiting KYC verification."
    },

    {
        "claim_id": "CL1007",
        "customer_id": "C104",
        "policy_id": "P1004",
        "claim_type": "Death Benefit",
        "claim_date": "2024-05-22",
        "hospital_or_garage": "N/A",
        "claimed_amount": "₹1,00,00,000",
        "approved_amount": "₹0",
        "claim_status": "Rejected",
        "processing_time": "10 Days",
        "surveyor": "Rohit Kumar",
        "documents_submitted": True,
        "remarks": "Policy expired before claim date."
    },

    {
        "claim_id": "CL1008",
        "customer_id": "C105",
        "policy_id": "P1005",
        "claim_type": "Hospitalization",
        "claim_date": "2024-04-14",
        "hospital_or_garage": "Sterling Hospital",
        "claimed_amount": "₹95,000",
        "approved_amount": "₹0",
        "claim_status": "Rejected",
        "processing_time": "5 Days",
        "surveyor": "Ankit Shah",
        "documents_submitted": True,
        "remarks": "Premium overdue. Policy suspended."
    },

    {
        "claim_id": "CL1009",
        "customer_id": "C105",
        "policy_id": "P1005",
        "claim_type": "Health Checkup",
        "claim_date": "2024-07-01",
        "hospital_or_garage": "Zydus Hospital",
        "claimed_amount": "₹8,000",
        "approved_amount": "₹0",
        "claim_status": "Pending",
        "processing_time": "In Progress",
        "surveyor": "Ankit Shah",
        "documents_submitted": True,
        "remarks": "Pending premium verification."
    },

    {
        "claim_id": "CL1010",
        "customer_id": "C106",
        "policy_id": "P1006",
        "claim_type": "Trip Cancellation",
        "claim_date": "2024-08-08",
        "hospital_or_garage": "N/A",
        "claimed_amount": "₹55,000",
        "approved_amount": "₹50,000",
        "claim_status": "Approved",
        "processing_time": "2 Days",
        "surveyor": "Sonia Arora",
        "documents_submitted": True,
        "remarks": "Flight cancelled due to weather."
    },

    {
        "claim_id": "CL1011",
        "customer_id": "C106",
        "policy_id": "P1006",
        "claim_type": "Lost Baggage",
        "claim_date": "2024-08-12",
        "hospital_or_garage": "N/A",
        "claimed_amount": "₹35,000",
        "approved_amount": "₹30,000",
        "claim_status": "Approved",
        "processing_time": "4 Days",
        "surveyor": "Sonia Arora",
        "documents_submitted": True,
        "remarks": "Approved after airline confirmation."
    },

    {
        "claim_id": "CL1012",
        "customer_id": "C101",
        "policy_id": "P1001",
        "claim_type": "Ambulance Charges",
        "claim_date": "2024-09-03",
        "hospital_or_garage": "AIIMS Delhi",
        "claimed_amount": "₹7,500",
        "approved_amount": "₹7,500",
        "claim_status": "Under Review",
        "processing_time": "2 Days",
        "surveyor": "Rakesh Sharma",
        "documents_submitted": True,
        "remarks": "Medical officer verification in progress."
    }
]