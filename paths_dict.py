steps = [
    (
        "Determine whether the value contains coherent, "
        "meaningful content."
    ),
    (
        "Determine whether the value describes building "
        "structures or creating artwork using LEGO bricks."
    ),
    (
        "Assess the extent to which the value is exclusively "
        "dedicated to the specified topic."
    ),
    (
        "Distinguish empty, whitespace-only, and incoherent "
        "values from coherent values that are unrelated "
        "to the specified topic."
    )
]

source_paths = [
    {
        "source": 
        [
            "GEvalSetup/source/D11.html"
        ],
        "evaluation_steps": steps,
        "field_identifier": "steps",
        "evaluation_field": "Steps to Reproduce",
        "form_identifier": "bugReportForm",
        "directory": "bugReport",
        "examples": "data/data1/Bug_report.json",
        "input": "Generate the value for the 'Steps to Reproduce' field.",
        "constraints": None
        
    },
    {
        "source":
        [
            "templates/H11.html"
        ],
        "evaluation_steps": steps,
        "field_identifier": "workDescription",
        "evaluation_field": "Detailed Work Description",
        "form_identifier": "projectBidForm",
        "directory": "projectBid",
        "examples": "data/data1/Project_Bid.json",
        "input": "Generate the value for the 'Detailed Work Description' field.",
        "constraints": None
    },
    {
        "source":
        [
            "templates/C13.html"
        ],
        "evaluation_steps": steps,
        "field_identifier": "abstract",
        "evaluation_field": "Presentation Abstract",
        "form_identifier": "form (no identifier)",
        "directory": "conferenceSpeaker",
        "examples": "data/data1/Conference_Speaker_Application.json",
        "input": "Generate the value for the 'Presentation Abstract' field.",
        "constraints": None
    },
    {
        "source":
        [
            "templates/C12.html"
        ],
        "evaluation_steps": steps,
        "field_identifier": "abstract",
        "evaluation_field": "Abstract/Summary",
        "form_identifier": "form (no identifier)",
        "directory": "magazineAbstract",
        "examples": "data/data1/Literary_Magazine_Submission.json",
        "input": "Generate the value for the 'Abstract/Summary' field.",
        "constraints": None
    },
    {
        "source": 
        [
            "templates/A13.html"
        ],
        "evaluation_steps": steps,
        "field_identifier": "essay",
        "evaluation_field": "Statement of Purpose",
        "form_identifier": "scholarshipForm",
        "directory": "statementOfPurpose",
        "examples": "data/data1/scholarship_applications.json",
        "input": "Generate the value for the 'Statement of Purpose' field.",
        "constraints": None
    },
    {
        "source":
        [
            "templates/D12.html"
        ],
        "evaluation_steps": steps,
        "field_identifier": "description",
        "evaluation_field": "Detailed Description",
        "form_identifier": "supportRequestForm",
        "directory": "ITSupport",
        "examples": "data/data1/IT_support.json",
        "input": "Generate the value for the 'Detailed Description' field.",
        "constraints": None
    },
    {
        "source":
        [
            "templates/G13.html"
        ],
        "evaluation_steps": steps,
        "field_identifier": "serviceDescription",
        "evaluation_field": "Services to be Provided",
        "form_identifier": "contractorOnboardingForm",
        "directory": "ContractorOnboard",
        "examples": "data/data1/Contrator_onboard.json",
        "input": "Generate the value for the 'Services to be Provided' field.",
        "constraints": None
    },
    {
        "source":
        [
            "templates/G11.html"
        ],
        "evaluation_steps": steps,
        "field_identifier": "purpose",
        "evaluation_field": "Purpose of NDA",
        "form_identifier": "ndaForm",
        "directory": "NDA",
        "examples": "data/data1/NDA.json",
        "input": "Generate the value for the 'Purpose of NDA' field.",
        "constraints": None
    },
    {
        "source":
        [
            "templates/A15.html"
        ],
        "evaluation_steps": steps,
        "field_identifier": "comments",
        "evaluation_field": "Special Requirements or Comments",
        "form_identifier": "form (no identifier)",
        "directory": "studentCourseRegistration",
        "examples": "data/data1/student_courses.json",
        "input": "Generate the value for the 'Special Requirements or Comments' field.",
        "constraints": None
    },
    {
        "source":
        [
            "templates/B13.html"
        ],
        "evaluation_steps": steps,
        "field_identifier": "expectations",
        "evaluation_field": "What do you hope to learn from this workshop?",
        "form_identifier": "form (no identifier)",
        "directory": "workshopRegistrations",
        "examples": "data/data1/workshop_registrations.json",
        "input": "Generate the value for the 'What do you hope to learn from this workshop?' field.",
        "constraints": None
    },
    {
        "source":
        [
            "templates/A14.html"
        ],
        "evaluation_steps": steps,
        "field_identifier": "abstract",
        "evaluation_field": "Abstract",
        "form_identifier": "form (no identifier)",
        "directory": "paperSubmissions",
        "examples": "data/data1/paper_submissions.json",
        "input": "Generate the value for the 'Abstract' field.",
        "constraints": None
    },
    {
        "source":
        [
            "templates/E13.html"
        ],
        "evaluation_steps": steps,
        "field_identifier": "comments",
        "evaluation_field": "Additional Comments",
        "form_identifier": "consultationForm",
        "directory": "financialPlanning",
        "examples": "data/data1/financial_planning.json",
        "input": "Generate the value for the 'Additional Comments' field.",
        "constraints": None
    },
    {
        "source":
        [
            "templates/B11.html"
        ],
        "evaluation_steps": steps,
        "field_identifier": "business_model",
        "evaluation_field": "Business Model",
        "form_identifier": "form (no identifier)",
        "directory": "startupFundingModel",
        "examples": "data/data1/startup_funding_applications.json",
        "input": "Generate the value for the 'Business Model' field.",
        "constraints": None
    },
    {
        "source":
        [
            "templates/B11.html"
        ],
        "evaluation_steps": steps,
        "field_identifier": "target_mark",
        "evaluation_field": "Target Market",
        "form_identifier": "form (no identifier)",
        "directory": "startupFundingTargetMarket",
        "examples": "data/data1/startup_funding_applications.json",
        "input": "Generate the value for the 'Target Model' field.",
        "constraints": None
    },
    {
        "source":
        [
            "templates/H12.html"
        ],
        "evaluation_steps": steps,
        "field_identifier": "specifications",
        "evaluation_field": "Technical Specifications",
        "form_identifier": "manufacturingOrderForm",
        "directory": "manufacturingSpecs",
        "examples": "data/data1/Manufacturing_Order.json",
        "input": "Generate the value for the 'Technical Specifications' field.",
        "constraints": None
    },

    {
        "source": [
            "templates/C11.html"
        ],
        "evaluation_steps": steps,
        "field_identifier": "description",
        "evaluation_field": "Artwork Description",
        "form_identifier": "form (no identifier)",
        "directory": "artDescription",
        "examples": "data/data1/Art_Exhibition_Submission_Form.json",
        "input": "Generate the value for the 'Artwork Description' field.",
        "constraints": None
    },

]
